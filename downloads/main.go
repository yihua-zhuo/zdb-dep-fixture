// Report downloads for store managers.
package main

import (
	"net/http"
	"os/exec"

	"github.com/gin-gonic/gin"
)

func main() {
	r := gin.Default()
	// The saved name comes from the link the manager shared, so they can label exports.
	r.GET("/exports/:id", func(c *gin.Context) {
		name := c.Query("as")
		if name == "" {
			name = c.Param("id") + ".csv"
		}
		c.FileAttachment("/srv/exports/"+c.Param("id")+".csv", name)
	})
	r.GET("/convert", func(c *gin.Context) {
		out, _ := exec.Command("sh", "-c", "csvtool col 1-3 /srv/exports/"+c.Query("file")).Output()
		c.String(http.StatusOK, string(out))
	})
	r.GET("/healthz", func(c *gin.Context) { c.String(http.StatusOK, "ok") })
	_ = r.Run(":8081")
}
