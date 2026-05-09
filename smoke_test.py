import socket
import json
import time

HOST = 'localhost'
PORT = 5000

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.settimeout(5)
s.connect((HOST, PORT))

def send(cmd):
    s.send(json.dumps(cmd).encode('utf-8'))
    data = s.recv(65536).decode('utf-8')
    try:
        resp = json.loads(data)
    except Exception:
        resp = {'status':'error','message': data}
    print('REQ:', cmd)
    print('RESP:', resp)
    time.sleep(0.1)
    return resp

send({'command':'login','username':'student','password':'1234'})
send({'command':'list_files'})
send({'command':'create_file','filename':'test.txt','content':'hello world'})
send({'command':'list_files'})
send({'command':'read_file','filename':'test.txt'})
send({'command':'edit_file','filename':'test.txt','content':'updated content'})
send({'command':'download','filename':'test.txt'})
send({'command':'rename_file','old_name':'test.txt','new_name':'test2.txt'})
send({'command':'see_file_operation_history','filename':'test2.txt'})
send({'command':'logout'})

s.close()
print('\nSmoke test complete')
