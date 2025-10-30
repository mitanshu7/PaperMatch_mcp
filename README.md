Run with docker:

```bash
docker build -t papermatch_mcp .
docker run -d -p 8010:8010 papermatch_mcp:latest
```

Run with podman(quadlets):

```bash
podman build --tag papermatch_mcp .

# Create folder for quadlet service
mkdir -p ~/.config/containers/systemd/
nano ~/.config/containers/systemd/papermatch_mcp.container
```

write the following:

```ini
[Container]
Image=localhost/papermatch_mcp:latest
AutoUpdate=local
PublishPort=8010:8010

[Service]
Restart=always

[Install]
WantedBy=default.target
```

```bash
systemctl --user daemon-reload
systemctl --user start papermatch_mcp.service
```