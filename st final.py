from tkinter import *
import speedtest
import mysql.connector

db_config = {"host": "localhost", "user": "root", "password": "tiger", "database": "speed_test_results", "port": 3306}

def save_to_database(ping, download, upload):
    connection = None
    
    try:
        connection = mysql.connector.connect(**db_config)
        cursor = connection.cursor()

        query = "INSERT INTO speed_test_results (ping, download, upload) VALUES (%s, %s, %s)"
        values = (ping, download, upload)
        cursor.execute(query, values)

        connection.commit()
        print("Speed test results saved to the database!")

    except mysql.connector.Error as e:
        print(f"Error saving to the database: {e}")

    finally:
        if connection is not None and connection.is_connected():
            cursor.close()
            connection.close()

def start_speed_test():
    try:
        test = speedtest.Speedtest()

        
        progress_label.config(text="Speed test in progress...")

        uploading = round(test.upload() / (1024 * 1024), 2)
        upload.config(text=uploading)

        downloading = round(test.download() / (1024 * 1024), 2)
        download.config(text=downloading)  
        Download.config(text=downloading)

        servernames = []
        test.get_servers(servernames)
        ping_val = test.results.ping
        ping.config(text=ping_val)

        
        progress_label.config(text="Speed test completed successfully!")
        
        
        save_to_database(ping_val, downloading, uploading)

    except Exception as e:
        
        progress_label.config(text=f"Error during speed test: {e}")

root = Tk()
root.title("Internet Speed Test")
root.geometry("360x600")
root.resizable(False, False)
root.configure(bg="#1a212d")

image_icon = PhotoImage(file="logo.png")
root.iconphoto(False, image_icon)

Top = PhotoImage(file="top.png")
Label(root, image=Top, bg="#1a212d").pack()

Main = PhotoImage(file="main.png")
Label(root, image=Main, bg="#1a212d").pack(pady=(40, 0))

start_button_image = PhotoImage(file="button.png")
start_button = Button(root, image=start_button_image, bg="#1a212d", bd=0, activebackground="#1a212d", cursor="hand2", command=start_speed_test)
start_button.place(x=75, y=500)

Label(root, text="PING", font="arial 10 bold", bg="#384056").place(x=50, y=0)
Label(root, text="DOWNLOAD", font="arial 10 bold", bg="#384056").place(x=140, y=0)
Label(root, text="UPLOAD", font="arial 10 bold", bg="#384056").place(x=260, y=0)

Label(root, text="MS", font="arial 7 bold", bg="#384056", fg="white").place(x=60, y=80)
Label(root, text="MBPS", font="arial 7 bold", bg="#384056", fg="white").place(x=165, y=80)
Label(root, text="MBPS", font="arial 7 bold", bg="#384056", fg="white").place(x=275, y=80)

Label(root, text="Download", font="arial 15 bold", bg="#384056", fg="white").place(x=140, y=280)
Label(root, text="MBPS", font="arial 15 bold", bg="#384056", fg="white").place(x=155, y=380)

ping = Label(root, text="00", font="arial 13 bold", bg="#384056", fg="white")
ping.place(x=70, y=60, anchor="center")

download = Label(root, text="00", font="arial 13 bold", bg="#384056", fg="white")
download.place(x=180, y=60, anchor="center")

upload = Label(root, text="00", font="arial 13 bold", bg="#384056", fg="white")
upload.place(x=290, y=60, anchor="center")

Download = Label(root, text="00", font="arial 40 bold", bg="#384056")
Download.place(x=185, y=350, anchor="center")

progress_label = Label(root, text="", font="arial 10", bg="#1a212d", fg="white")
progress_label.place(x=40, y=580)

root.mainloop()
