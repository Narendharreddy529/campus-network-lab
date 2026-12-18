#!/usr/bin/env python3
"""Task 2: seven-switch ring (6 lecture rooms + server room) run by ONOS."""
from mininet.cli import CLI
from mininet.link import TCLink
from mininet.log import setLogLevel, info
from mininet.net import Mininet
from mininet.node import OVSSwitch, RemoteController


def topology():
    net = Mininet(controller=None, switch=OVSSwitch, link=TCLink,
                  build=False)

    info('*** Adding the ONOS remote controller\n')
    net.addController('c0', controller=RemoteController,
                      ip='127.0.0.1', port=6653)

    info('*** Adding one switch per room\n')
    # s1=A, s2=B, s3=C, s4=D, s5=Server room, s6=E, s7=F
    s = {i: net.addSwitch('s%d' % i, protocols='OpenFlow13')
         for i in range(1, 8)}

    info('*** Adding hosts and servers (Class B /16)\n')
    for i, sw in enumerate([1, 2, 3, 4, 6, 7], start=1):
        host = net.addHost('h%d' % i, ip='172.16.0.%d/16' % i,
                           mac='00:00:00:00:00:%02d' % i)
        net.addLink(host, s[sw], bw=100)
    for i in (1, 2):
        srv = net.addHost('srv%d' % i, ip='172.16.0.%d/16' % (100 + i),
                          mac='00:00:00:00:00:1%d' % i)
        net.addLink(srv, s[5], bw=100)

    info('*** Building the ring A-B-C-D-Server-F-E-A\n')
    ring = [1, 2, 3, 4, 5, 7, 6]
    for a, b in zip(ring, ring[1:] + ring[:1]):
        net.addLink(s[a], s[b], bw=100)

    net.build()
    net.start()
    CLI(net)
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
