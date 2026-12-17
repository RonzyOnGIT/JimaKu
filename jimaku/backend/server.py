from http.server import (
    HTTPServer,
    BaseHTTPRequestHandler
)
import socketserver


PORT = 6700
address = "127.0.0.0"



'''
    Looks like HTTPServer is subclass of TCPServer which is a subclass of BaseServer
    BaseServer is base class for server classes
    constructor method(server_address, RequestHandlerClass)
'''

server_address = (address, PORT)

# once this gets called, the constructor will bind server address, and start the server (starts listening on port)
HTTPServer(server_address=server_address, RequestHandlerClass=BaseHTTPRequestHandler)

'''
    so far the constructor:
        assigns instance variables server_address and request handlerclass
        assigns a socket object as well as instance var as well

        after it calls the constructor and initializes that
        it binds server and activates server

        after all that is done, then I just call serve_forever()? 

        get_request() -> returns (socket object, (client_address, port))
    
    figure out what is requesthandler class
'''

# I maybe look into adding change to this by adding file descriptor or something and 
# not having to rely on polling
HTTPServer.serve_forever()


