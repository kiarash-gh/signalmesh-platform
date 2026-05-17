package auth

import (
	"errors"
	"github.com/golang-jwt/jwt/v5"
)

var secret = []byte("super-secret-key")

func ValidateToken(tokenStr string) (string, error) {

	token, err := jwt.Parse(tokenStr, func(token *jwt.Token) (interface{}, error) {
		return secret, nil
	})

	if err != nil || !token.Valid {
		return "", errors.New("invalid token")
	}

	claims := token.Claims.(jwt.MapClaims)

	userID := claims["user_id"].(string)

	return userID, nil
}