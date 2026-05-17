package ws

import (
	"github.com/gorilla/websocket"
)

type Client struct {
	ID     string
	Conn   *websocket.Conn
	Send   chan []byte
	Hub    *Hub
	UserID string
}

func (c *Client) readPump() {

	defer func() {
		c.Hub.Unregister <- c
		c.Conn.Close()
	}()

	for {

		_, message, err := c.Conn.ReadMessage()
		if err != nil {
			break
		}

		// send to hub
		c.Hub.Broadcast <- message
	}
}

func (c *Client) writePump() {

	for msg := range c.Send {

		err := c.Conn.WriteMessage(websocket.TextMessage, msg)
		if err != nil {
			break
		}
	}
}