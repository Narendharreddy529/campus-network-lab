#!/usr/bin/env python3
"""Task 3: 2 hosts, 3 switches and a NAT gateway to the internet."""
from mininet.cli import CLI
from mininet.log import setLogLevel, info
from mininet.net import Mininet
from mininet.node import OVSSwitch

GATEWAY = '10.0.0.254'


def topology():
    net = Mininet(controller=None, switch=OVSSwitch, ipBase='10.0.0.0/24')

    info('*** Adding switches (standalone learning switches)\n')
    s1, s2, s3 = [net.addSwitch(n, failMode='standalone')
                  for n in ('s1', 's2', 's3')]

    info('*** Adding hosts\n')
    h1 = net.addHost('h1', ip='10.0.0.1/24', defaultRoute='via ' + GATEWAY)
    h2 = net.addHost('h2', ip='10.0.0.2/24', defaultRoute='via ' + GATEWAY)

    info('*** Adding links\n')
    net.addLink(h1, s1)
    net.addLink(h2, s1)
    net.addLink(s1, s2)
    net.addLink(s2, s3)

    info('*** Adding NAT on s3 (the path to the cloud)\n')
    net.addNAT(name='nat0', connect=s3, ip=GATEWAY + '/24').configDefault()

    net.start()
    CLI(net)
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
