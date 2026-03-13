class TV:
    def __init__(self):
        self.channel = 1
        self.volume = 0 
        self.on = False 

    def turnOn(self):
        self.on = True

    def turnOff(self):
        self.on = False

    def setVolume(self, volume):
        self.volume = volume

    def setChannel(self, channel):
        if(channel>1 and channel<13) :
            self.channel = channel
        else :
            print("channel Error")

    def getVolume(self):
        return self.volume 

    def getChannel(self):
        return self.channel

tv = TV()
tv.turnOn()
tv.setChannel(15)
tv.setVolume(6)

print("TV의 채널: ", tv.channel, "TV의 음량:", tv.volume);

#print("TV의 채널: ", tv.getChannel(), "TV의 음량:", tv.getVolume());