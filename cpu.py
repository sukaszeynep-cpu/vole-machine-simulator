# cpu.py - Vole işlemcisi: yazmaçlar, PC, IR, fetch, decode, execute döngüsü

MAX_STEPS = 1000         #donguyu kontrol
from memory import load, load_immediate, store, indirect_load, indirect_store, output

class CPU:

    def __init__(self, memory, start_pc=0, float8_handler=None):
        self.memory = memory
        self.registers = [0] * 16  # R0 den RF ye (0x00 .. 0xFF)
        self.pc = start_pc % 256   # program counter
        self.ir = 0            # instruction register
        self.step_count = 0        
        self.halted = False
        self.stop_reason = None     
        self.stop_pc = None
        self.float8 = float8_handler
        self.trace_entries = []
        self.overflow = False      # son ADD taşması kontrol
        self.outputs = []
        self.son_cikti = None


    def fetch(self):
        adres = self.pc                  # 1) PC'nin şu anki değeri
        ilk   = self.memory[adres]       # 2) o adresteki bayt
        ikinci = self.memory[(adres + 1) % 256]      # 3) FFten sonra 00a dönmesi için % 256 kullandım
        self.ir = ilk * 256 + ikinci               # 4) ikisini birleştir (* 256 +)
        self.pc = (adres + 2) % 256                 # 5) PC'yi 2 artır (% 256)
        return adres

    
    def decode(self, instruction):
        metin = format(instruction, "04X")     # sayıyı 4 basamaklı yazıya çevirdim
        op = int(metin[0], 16)
        r  = int(metin[1], 16)                      
        s  = int(metin[2], 16)
        t  = int(metin[3], 16)
        xy = int(metin[2:4], 16)           # son iki basamak birlikte
        return op, r, s, t, xy

    def execute(self, op, r, s, t, xy):
        R = self.registers
        self.overflow = False      # her komutta önce sıfırla                 

        if op == 4:                         # MOVE  40RS
            R[t] = R[s]

        elif op == 5:                       # ADD 
            a = R[s]
            b = R[t]
            sonuc = (a + b) % 256
            R[r] = sonuc

            a_negatif = a >= 128
            b_negatif = b >= 128
            sonuc_negatif = sonuc >= 128

            if a_negatif == b_negatif and sonuc_negatif != a_negatif:
                self.overflow = True

        elif op == 6:                       # FLOAT ADD
            try:
                R[r] = self.float8.add_float(R[s], R[t])
            except OverflowError:
                self.halted = True
                self.stop_reason = "FLOAT OVERFLOW"

        elif op == 7:                       # OR
            R[r] = R[s] | R[t]

        elif op == 8:                       # AND
            R[r] = R[s] & R[t]

        elif op == 9:                       # XOR
            R[r] = R[s] ^ R[t]
        elif op == 0xA:                     # ROTATE  AR0X
            deger = R[r]
            for i in range(t):
                en_sag_bit = deger % 2
                deger = deger // 2 + en_sag_bit * 128
            R[r] = deger

        elif op == 0xB:                     # JUMP  BRXY : R[r] == R[0] ise XYye atla
            if R[r] == R[0]:
                self.pc = xy

        elif op == 0xC:                     # HALT
            self.halted = True
            self.stop_reason = "HALT"

        elif op == 1:
            load(self.memory, R, r, xy)
        elif op == 2:
            load_immediate(R, r, xy)
        elif op == 3:
            store(self.memory, R, r, xy)
        elif op == 0xD:
            indirect_load(self.memory, R, r, t)
        elif op == 0xE:
            indirect_store(self.memory, R, r, t)
        elif op == 0xF:
            yazi = output(R, r, t, self.float8)
            self.outputs.append(yazi)
            self.son_cikti = yazi

        elif op == 0:                       # geçersiz komut
            self.halted = True
            self.stop_reason = "INVALID INSTRUCTION"
            
    def step(self):
        self.son_cikti = None
        eski_reg = self.registers[:]                       
        eski_mem = self.memory[:]
        adres = self.fetch()                              # 1) getir
        op, r, s, t, xy = self.decode(self.ir)             # 2) çöz
        komut = self.disassemble(op, r, s, t, xy)            
        self.execute(op, r, s, t, xy)                       # 3) yürüt
        self.step_count = self.step_count + 1
        etki = ""                                          
        for i in range(16):
            if self.registers[i] != eski_reg[i]:
                etki = etki + self.reg(i) + "=" + format(self.registers[i], "02X") + " "
        for a in range(256):
            if self.memory[a] != eski_mem[a]:
                etki = etki + "[" + format(a, "02X") + "]=" + format(self.memory[a], "02X") + " "
        if self.son_cikti is not None:
            etki = etki + "output: " + self.son_cikti
        if self.overflow:
            etki = etki + "overflow"

        satir = "  " + format(self.step_count, "4") + " " + format(adres, "02X") + " " + format(self.ir, "04X") + "  " + format(komut, "<23") + etki
        self.trace_entries.append(satir.rstrip())          

        if self.halted:
            self.stop_pc = adres                        # durduğu komutun adresi
        return adres

    def run(self):
        while not self.halted:                             # durmadığı sürece dön
            if self.step_count >= MAX_STEPS:
                self.halted = True
                self.stop_reason = "STEP LIMIT REACHED"
                self.stop_pc = self.pc
                break
            self.step()

    def reg(self, n):
        return "R" + format(n, "X")

    def disassemble(self, op, r, s, t, xy):
        sayi = format(xy, "02X")
        adr = "[" + sayi + "]"
        if op == 1:
            return "LOAD " + self.reg(r) + " <- " + adr
        elif op == 2:
            return "LOAD " + self.reg(r) + " <- " + sayi
        elif op == 3:
            return "STORE " + adr + " <- " + self.reg(r)
        elif op == 4:
            return "MOVE " + self.reg(t) + " <- " + self.reg(s)
        elif op == 5:
            return "ADD " + self.reg(r) + " <- " + self.reg(s) + " + " + self.reg(t)
        elif op == 6:
            return "FADD " + self.reg(r) + " <- " + self.reg(s) + " + " + self.reg(t)
        elif op == 7:
            return "OR " + self.reg(r) + " <- " + self.reg(s) + " OR " + self.reg(t)
        elif op == 8:
            return "AND " + self.reg(r) + " <- " + self.reg(s) + " AND " + self.reg(t) 
        elif op == 9:
            return "XOR " + self.reg(r) + " <- " + self.reg(s) + " XOR " + self.reg(t)
        elif op == 0xA:
            return "ROTATE " + self.reg(r) + " right " + str(t)
        elif op == 0xB:
            if r == 0:
                return "JUMP " + sayi
            else:
                return "JUMP " + sayi + " if " + self.reg(r) + " == R0"
        elif op == 0xC:
            return "HALT"
        elif op == 0xD:
            return "LOAD " + self.reg(r) + " <- [" + self.reg(t) + "]"
        elif op == 0xE:
            return "STORE [" + self.reg(t) + "] <- " + self.reg(r)
        elif op == 0xF:
            modlar = ["hex", "signed", "char", "float"]
            return "OUT " + self.reg(r) + " as " + modlar[t]
        else:
            return "INVALID"