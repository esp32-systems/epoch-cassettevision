#!/usr/bin/env python3
# *******************************************************************************************
# *******************************************************************************************
#
#       Name :      machine.py
#       Purpose :   What belongs to the Cassette Vision in control.py.
#       Date :      27th December 2026
#       Author :    Paul Robson (paul@robsons.org.uk) and claude.ai
#
# *******************************************************************************************
# *******************************************************************************************
#
#       control.py is the same in every emulator. The settings, and what they do, are at its start.
#
# *******************************************************************************************
# *******************************************************************************************

from control import *

NAME = "the Cassette Vision"
GREETING = "CVCONTROL"
HAS = "try sound regs joy menu"
FRAME_RATE = 1e6 / 16683   # 59.94 frames a second
PARTS = [("machine","the CPU and the raster"),("video","drawing the lines that have changed"),
         ("frame","reading the controls"),("control","control.py's commands"),
         ("menu","the menu and the special keys"),("update","COMUpdate : USB and keyboard polling")]
REGISTERS = ["A1","A2","A3","A4","H","L","X4","L2","PC","STB","MODE","SKIP","S0","S1","S2","VC","HC","FLS","FRS"]
REGISTER_ROW = 10
JOYSTICK = { "start":0x01,"select":0x02,"aux":0x04,"l1l":0x08,"l1r":0x10,"l2l":0x20,"l2r":0x40,  # HOLD's bits
             "p1":0x80,"p2":0x100,"p3":0x200,"p4":0x400,"gun":0x800 }
PLAYERS = {}
START_DIRECTORY = "/software/epoch-cassettevision/carts"

@Command("cart [name | -]","what cartridge is in, or change it","media",(0,1))
def Cart(link,storage,words,args):
    if words and words[0] != "?":                                               # (? once asked what is in.)
        link.Command("CART",*([] if words[0].lower() in ("-","none") else [ Name(words[0]) ]),timeout = 60)
    ShowIn("cartridge",Text(link.Command("GETCART")))

@Command("start <file>","put in a cartridge that is on the storage, and start it","media",(1,1))
def Start(link,storage,words,args):
    link.Command("CART",Name(words[0]),timeout = 60)

def Joystick(link,player,bits):
    link.Command("HOLD","{0:X}".format(bits),"0")

@Command("peek [address] [count]","show its RAM, which is 128 bytes of 7 bits","memory",(0,2))
def Peek(link,storage,words,args):
    address = Number(words[0]) if words else 0
    count = Number(words[1]) if len(words) > 1 else 0x80 - address
    data = ReadMemory(link,address,count)
    for i in range(0,len(data),16):
        print("{0:02X}  {1}".format((address + i) & 0x7F," ".join(data[j:j+4].hex().upper() for j in range(i,min(i + 16,len(data)),4))))

@Command("course <1-5>","the slide switch","input",words = (1,1))
def CourseCommand(link,storage,words,args):
    link.Command("COURSE","{0:X}".format(int(words[0])))

@Command("dial <1-4> [0-125]","hold a dial somewhere ; with no value, let it go","input",words = (1,2))
def DialCommand(link,storage,words,args):
    link.Command("DIAL",*["{0:X}".format(int(w)) for w in words])

@Command("aim [<dot> <row>]","point the gun (0-90, 0-59) ; alone, let it go","input",words = (0,2))
def AimCommand(link,storage,words,args):
    link.Command("AIM",*["{0:X}".format(int(w)) for w in words])

@Command("rom <address> [count]","words of the program (cvdis disassembles a cartridge)",words = (1,2))
def RomCommand(link,storage,words,args):
    address,count = Number(words[0]),Number(words[1]) if len(words) > 1 else 0x40
    text = link.Command("ROM","{0:X}".format(address),"{0:X}".format(count))
    for i in range(0,count,8):
        print("{0:03X}  {1}".format(address + i," ".join(text[j*3:j*3+3] for j in range(i,min(i + 8,count)))))
