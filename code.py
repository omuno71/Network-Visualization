from pyvis.network import Network
import csv

Schools = ['EPHS','RDE','LDC','GRE','JNS','_KE_','SLE','RVE','BVE','ECC','SME','SHE','RVLA','HBG','_KES_','LES','CCWIN','EPJRHS','MEM']
switch = [] #LocalDevice / [3]
kinect = [] #RemoteDevice/[0]
path =[] # LocalPort/[5]
localIP=[] #LocalIP/[4]
remoteIP=[] #RemoteIP/[1]
remotePort=[] #RemotePort/[2]
connectType =[] #ConnectionType / [6]

# Open csv file named network.csv
with open('network.csv', newline='') as csvfile:
    reader = csv.reader(csvfile)
    next(reader) # Skip the header
    for row in reader:
      if row[4] != 'Unknown':
        switch.append(row[3])
        kinect.append(row[0])
        path.append(row[5])
        localIP.append(row[4])
        remotePort.append(row[2])
        remoteIP.append(row[1])
        connectType.append(row[6])



# Create network(directed graph)
net = Network(notebook=True, cdn_resources='in_line', directed='true',bgcolor="#000000")

for i in range(len(Schools)):
  link = 0

  # Create school name node
  net.add_node(Schools[i], label=Schools[i], color="red",font={'color':'white'})

  for j in range(len(kinect)):
    if Schools[i] in kinect[j]:
      # Create Local and Remote Device Nodes
      net.add_node(kinect[j],lable=kinect[j], shape='box',title=remoteIP[j])
      net.add_node(switch[j], label=switch[j], shape='box',title=localIP[j])

      # Connection between MDF_1 and school name
      if link ==0:
        if 'MDF_1' in switch[j]:
          net.add_edge(Schools[i], switch[j])
          link = link + 1

      # Copper/Fiber Connection Color
      if(connectType[j] == 'Copper'):
        net.add_edge(switch[j], kinect[j], title='LocalPort:' + path[j] + '\nRemotePort:' + remotePort[j],color='orange')
      else:
        net.add_edge(switch[j], kinect[j], title='LocalPort:' + path[j] + '\nRemotePort:' + remotePort[j],color='yellow')

# Formatting options/Makes each edge around the same size
net.set_options("""
var options = {
  "physics": {
    "forceAtlas2Based": {
      "springLength": 100,
      "springConstant": 0.08
    },
    "minVelocity": 0.75,
    "solver": "forceAtlas2Based"
  }
}
""")


net.show('network.html')

from google.colab import output
output.enable_custom_widget_manager()

from IPython.display import IFrame
IFrame('network.html', width=600, height=600)

from IPython.core.display import display, HTML
display(HTML('network.html'))

