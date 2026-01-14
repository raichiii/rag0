# Retrieval Augmented Generation (RAG) by Python

![デモ画像](./img/demo.png)

## Usage

```bash
docker-compose exec app python main.py
```

## One-time setup

```bash
cp -n .env.example .env
docker-compose up -d
docker-compose exec app bash -c /root/setup.sh
```

## References

https://qiita.com/straygizmo/items/7024e7345c3fb5ed923e#2-docker%E7%89%88ollama%E3%81%AE%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%ABgpu%E5%AF%BE%E5%BF%9C%E3%81%82%E3%82%8A
