package ws

import (
	"net/http"

	"github.com/gorilla/websocket"
	"signalmesh-ws/auth"
)

var upgrader = websocket.Upgrader{
	CheckOrigin: func(r *http.Request) bool {
		return true
	},
}

func ServeWS(hub *Hub, w http.ResponseWriter, r *http.Request) {

	token := r.URL.Query().Get("token")

	userID, err := auth.ValidateToken(token)
	if err != nil {
		http.Error(w, "Unauthorized", http.StatusUnauthorized)
		return
	}

	conn, err := upgrader.Upgrade(w, r, nil)
	if err != nil {
		return
	}

	client := &Client{
		ID:     userID,
		UserID: userID,
		Conn:   conn,
		Send:   make(chan []byte),
		Hub:    hub,
	}

	hub.Register <- client

	go client.readPump()
	go client.writePump()
}