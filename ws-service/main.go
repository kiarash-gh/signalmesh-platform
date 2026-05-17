package main

import (
	"net/http"

	"signalmesh-ws/ws"
)

func main() {

	hub := ws.NewHub()

	go hub.Run()

	http.HandleFunc("/ws", func(w http.ResponseWriter, r *http.Request) {
		ws.ServeWS(hub, w, r)
	})

	http.ListenAndServe(":8081", nil)
}