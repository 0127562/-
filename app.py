import os
from pathlib import Path
from flask import Flask, render_template
import getpass


## for base ##
app = Flask(__name__)
app.config['TEMPLATES_AUTO_RELOAD'] = True
paww = Path("passwd.txt")

## files ##
file_all = Path("media")
file_photo = Path("media/images")
file_video = Path("media/video")
file_audio = Path("media/audio")
file_docs = Path("media/docs")
file_oher = Path("media/other")

####################
## setup on start ##
####################

def passwd():
    while True:
        print("create password minimum 8 simvols")
        passw1 = getpass.getpass("::")
        if len(passw1) <= 7:
            print("password not longer that 8 simvols")
            continue
        else:
            print("enter same password again")
            passw2 = getpass.getpass("::")
            if passw2 == passw1:
                print("DONE!")
                with open("passwd.txt", "w") as f:
                    f.write(passw1)
                start_on()


def start_on():
    if paww.exists():
        print("have password")
        print("next")
        print("-H to help")
        print("remainder: if you want to use server not as local host use ngrok or other tunneling service")
        while True:
            asd = input(">>> ")

            if asd == "-H":
                print("remainder: if you want to use server not as local host use ngrok or other tunneling service")
                print("to start server: serv-start")
                print("to update password: passwd")
                print("check foldsers: --media/*(for all folders)")
                print("exit: exit or -X")
            elif asd == "serv-start":
                print("Starting Flask server...")
                app.run(host="0.0.0.0", port=5000)
            elif asd == "passwd":
                passwd()
            elif asd == "exit" or asd == "-X":
                break
            elif asd == "--media/*":
                print("checking folders...")
                if file_all.exists():
                    print("media folder: exist")
                else:
                    print("media folder: not exist")
                if file_photo.exists():
                    print("photo folder: exist")
                else:
                    print("photo folder: not exist")
                if file_video.exists():
                    print("video folder: exist")
                else:
                    print("video folder: not exist")
                if file_audio.exists():
                    print("audio folder: exist")
                else:
                    print("audio folder: not exist")
                if file_docs.exists():
                    print("docs folder: exist")
                else:
                    print("docs folder: not exist")
                if file_oher.exists():
                    print("other folder: exist")
                else:
                    print("other folder: not exist")
            else:
                print(f"no such comand: {asd}")
                print("for help type -H")

    else:
        print("no password file please create it")
        passwd()

##################
## server setup ##
##################

@app.route('/')
def home():
    return render_template('main_page/index.html')

###################
## start service ##
###################
start_on()