from tkinter import *
from tkinter import ttk
import random
import time

old_entry = ''
root = Tk()
root.title("Typing Test")
frm = ttk.Frame(root,padding=50)
root.geometry('475x300')
frm.grid()
last_click_time = None
ipt_complete = False
delay = 0
error_value = ''
words =  [
    "apple", "banana", "orange", "grape", "kiwi", "pear", "strawberry", "blueberry", "watermelon", "pineapple",
    "carrot", "broccoli", "potato", "tomato", "cucumber", "lettuce", "spinach", "onion", "garlic", "pepper",
    "dog", "cat", "bird", "fish", "rabbit", "hamster", "turtle", "snake", "lizard", "frog",
    "book", "pen", "pencil", "paper", "notebook", "marker", "eraser", "ruler", "scissors", "glue",
    "computer", "keyboard", "mouse", "monitor", "printer", "speaker", "headphones", "microphone", "webcam", "router",
    "year", "last", "call", "all", "line", "now", "order", "follow", "so", "example",
    "love", "hate", "happy", "sad", "angry", "excited", "tired", "energetic", "hungry", "full",
    "thirsty", "cold", "hot", "warm", "cool", "fast", "slow", "quick", "long", "short",
    "tall", "small", "big", "large", "tiny", "huge", "wide", "narrow", "deep", "shallow",
    "old", "new", "young", "old", "ancient", "modern", "early", "late", "soon", "later",
    "yesterday", "today", "tomorrow", "day", "night", "morning", "afternoon", "evening", "noon", "midnight",
    "sun", "moon", "star", "sky", "cloud", "rain", "snow", "wind", "storm", "weather"
]

def get_words(len,l_sug):
    global para
    global words
    global exec_lsug
    exec_lsug = l_sug
    
    para = ''
    for i in range(len):
        para += ' ' + random.choice(words)
    
    start_test()
    words = len


def destroy_buttons():
    ten_words.destroy()
    twenty_words.destroy()
    thirty_words.destroy()
    forty_words.destroy()
    find_slow_letter.destroy()
    welcome_label.destroy()


def after_Instruction():
    global myentry
    global wpm_entry
    instruction_label.destroy()
    
    

  
        
    myentry = Entry(root,width=35)
    myentry.grid(row=1, column=0, columnspan=3, padx=0, pady=0)

    txt_label = ttk.Label(frm,text= para,wraplength=400,font= ('Times New Roman',16))
    txt_label.grid(column=1,row=0)
    myentry.bind("<Key>",corrections)
    myentry.bind("<Return>",start_timer)
        
    

def start_test():
    global myentry
    global start_test
    
    global txt_label
    global instruction_label
    destroy_buttons()


    instruction_label = ttk.Label(frm,text= 'press enter just before starting the test and press enter once finished',wraplength=400,font= ('Times New Roman',10))
    instruction_label.grid(row=0,column=0)
    root.after(2000,after_Instruction)
    
    
    
    
    
        
    
    


def corrections(event):
    global myentry
    global error
    text = myentry.get()

    error = 0
    l_para = para.split()
    l_text = text.split()


    
    if len(l_para)-len(l_text) > 0:
        for i in range(len(l_text)):
            if l_para[i] != l_text[i]:
                error+=1
        error += len(l_para)-len(l_text)
    elif len(l_para)-len(l_text) < 0:
        for i in range(len(l_para)):
            if l_para[i] != l_text[i]:
                error+=1
        error += len(l_text) - len(l_para)
    else:
        for i in range(len(l_text)):
            if l_para[i] != l_text[i]:
                error+=1


    
    accuracy(error,len(l_para))



def accuracy(err,len):
    global accuracy_v
    accuracy_v = len - err/len*100
    accuracy_V = 100 + accuracy_v
    



def start_timer(event):
    global startbutton
    global last_click_time
    global ipt_complete
    if last_click_time is None:
        last_click_time = time.time()
        
             
        
    else:
        elapsed_time = int(time.time()-last_click_time)
        print('time between press:',elapsed_time)
        ipt_complete = True
        wpm(elapsed_time)
        txt_label.destroy()
        myentry.destroy()
        info_label()

        





    
    


def unique_error():
    global unique_error
    unique_error = ''
    for i in error_value:
        if i not in unique_error:
            unique_error += i





def get_free_time (event):
    global lpms
    global myentry
    global txt_label
    wpm = wpm_entry.get()
    wps = (int(wpm)*6)/60
    lpms = 1000/wps
    wpm_entry.destroy()

    #myentry = Entry(root,width=35)
    #myentry.grid(row=9, column=0, columnspan=3, padx=0, pady=0)

    txt_label = ttk.Label(frm,text= para,wraplength=400,font= ('Times New Roman',16))
    txt_label.grid(column=1,row=0)
    myentry.bind("<Key>",corrections)
    myentry.bind("<Return>",start_timer)
   


def wpm(time):
    global wrpm
    if int(time) != 0:
        wrpm = int((words/time)*60)
    else:
        wrpm = 0
    


def info_label():

    if wrpm >= 35 and wrpm <= 40:
        comparison = 'that means you have an average typing speed.'
    elif wrpm < 35:
        comparison = 'that means you have a below average typing speed.'
    elif wrpm > 40:
        comparison = 'that means you have an above average typing speed.'

    

    if exec_lsug:
        lsug_label = ttk.Label(root, text= f"when comparing to your average words per minute, you are slow to input {unique_error} letters. You should try practising these. ", font=("Times New Roman", 16),wraplength=440)
        lsug_label.grid(row = 0, column = 0)
    else:
        info_label = ttk.Label(root, text= f"You have completed the test with {wrpm} words per minute,{comparison}You had {accuracy_v}% accuracy with {error} errors. check out letter suggest option to see where you are going wrong.", font=("Times New Roman", 16),wraplength=440)
        info_label.grid(row = 0, column = 0)


ten_words= Button(root,text='10 words test',padx=40,pady=20,command=lambda:get_words(10,False))
ten_words.grid(row=1,column = 0)
twenty_words= Button(root,text='20 words test',padx=40,pady=20,command=lambda:get_words(20,False))
twenty_words.grid(row=1,column = 1)
thirty_words= Button(root,text='30 words test',padx=40,pady=20,command=lambda:get_words(30,False))
thirty_words.grid(row=1,column = 2)
forty_words= Button(root,text='40 words test',padx=40,pady=20,command=lambda:get_words(40,False))
forty_words.grid(row=2,column =0)


find_slow_letter = Button(root,text='give_suggestions',padx=30,pady=20,command=lambda:get_words(10,True))
find_slow_letter.grid(row=2,column = 1)

welcome_label = ttk.Label(root, text="Welcome to Typing Test", font=("Times New Roman", 16))


welcome_label.grid(row=0, column=1, columnspan=3, pady=20, sticky="nsew")


root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)
root.grid_columnconfigure(2, weight=1)
root.grid_rowconfigure(0, weight=1)

root.mainloop()
