import httpx

client = httpx.Client(base_url="http://127.0.0.1:8070", trust_env=False, timeout=90)
for i in range(1, 17):
    r = (
        client.post("/observe", json={"src": f"/sample_data/c/{i:02}.png"})
        .raise_for_status()
        .json()
    )
    assert (
        r["quality"]
        and (r["mask"] >= 65) == (i <= 4)
        and (r["box"] >= 85) == (5 <= i <= 8)
    ), i
print("08 sequence 4 parcel 4 controls 8 OK")
