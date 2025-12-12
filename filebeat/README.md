#### Filebeat

First go into the filebeat directory. First thing to do is to make `root` owner of the file `filebeat/filebeat.yml` (just a quirk filebeats requires) 
```
cd filebeat
sudo chown -R root filebeat/filebeat.yml
```
Now, you will find filebeat-compose.yml here.

You need to mount the <mark>folder of your logs files</mark> to <mark>/var/log/app:ro</mark> of the container.

---

**Example**
Say your logs are at /home/username/app/info.log

Then you mount that folder (not the file) in filebeat-compose.yml's volume. It is the second line, which now contains ./logs/.

So it will look something as follows-

```
volumes:
      - ./filebeat/filebeat.yml:/usr/share/filebeat/filebeat.yml:ro
      - /home/username/app:/var/log/app:ro 
```

> **NOTE**: All the log files must end with \*.log. This is the format the filebeat looks for inside the folder that you provided.
> Every change to any of the \*.log file in the mounted folder will be detected by filebeat and sent to the ELK stack.

---

Now you can simply

```
docker compose -f filebeat-compose.yml up -d
```

### Kibana

You can see the **every line of every .log** file sent on http://localhost:5601

Then
☰ → Analytics → Discover

(There you should see a line saying something like "You have new data", it requires creating views to see that data. I will just be there to see this through, so call me up...)
