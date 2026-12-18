#!/usr/bin/env python3
"""Task 1: two linked APs, two stations, STA1 moves from AP1 to AP2.
Run: sudo python3 task1_wifi.py          (with mobility)
     sudo python3 task1_wifi.py -static  (for the 'before' screenshot)
"""
import sys

from mininet.log import setLogLevel, info
from mn_wifi.cli import CLI
from mn_wifi.link import wmediumd
from mn_wifi.net import Mininet_wifi
from mn_wifi.node import OVSKernelAP
from mn_wifi.wmediumdConnector import interference

KEY = '25115770'              # WPA2 password = student ID
SSID = 'WMCN-25115770'        # same SSID on both APs so STA1 can roam


def topology():
    net = Mininet_wifi(accessPoint=OVSKernelAP, link=wmediumd,
                       wmediumd_mode=interference)

    info('*** Adding stations (Class C private addresses)\n')
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01',
                          ip='192.168.10.1/24', passwd=KEY, encrypt='wpa2',
                          position='30,35,0', range=20, min_v=1, max_v=5)
    udp = net.addStation('udp', mac='00:00:00:00:00:02',
                         ip='192.168.10.2/24', passwd=KEY, encrypt='wpa2',
                         position='85,35,0', range=20)

    info('*** Adding access points\n')
    common = dict(ssid=SSID, mode='g', passwd=KEY, encrypt='wpa2',
                  failMode='standalone', model='DI524', range=35)
    ap1 = net.addAccessPoint('ap1', mac='00:00:00:00:01:01', channel='1',
                             position='30,50,0', **common)
    ap2 = net.addAccessPoint('ap2', mac='00:00:00:00:01:02', channel='6',
                             position='75,50,0', **common)

    net.setPropagationModel(model='logDistance', exp=4)
    net.configureNodes()

    info('*** Wired link between the APs (linear topology)\n')
    net.addLink(ap1, ap2)

    net.plotGraph(max_x=120, max_y=100)

    if '-static' not in sys.argv:
        # STA1 walks 45 m between t=10 s and t=20 s (4.5 m/s)
        net.startMobility(time=0)
        net.mobility(sta1, 'start', time=10, position='30,35,0')
        net.mobility(sta1, 'stop', time=20, position='75,35,0')
        net.stopMobility(time=21)

    info('*** Starting network\n')
    net.build()
    ap1.start([])      # no controller: standalone switching
    ap2.start([])

    CLI(net)
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
