FROM alpine:3.18

RUN apk add --no-cache python3 py3-pip bash curl

WORKDIR /attacker

COPY rev.py .

CMD ["/bin/bash"]
