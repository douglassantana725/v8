connect('weblogic', '7F5UkARA', 't3://napsbsub03.cvc.com.br:7001')

domainRuntime()
sbSessionMBean = findService('SessionManagement', 'com.bea.wli.sb.management.configuration.SessionManagementMBean')

if sbSessionMBean is None:
    print("Erro: SessionManagementMBean não encontrado.")
    disconnect()
    exit()

sessionName = 'DesativarVariosProxiesSession'
sbSessionMBean.createSession(sessionName)

proxyServicePaths = [
    'GatewayPagamentos',
    'OSBProjectGatewayHoteis',
    'OSBPromotionProject',
    'VirtualCard',
    'GatewayIngresso'
]

sbMBean = findService('ALSBBindingManagement', 'com.bea.wli.sb.management.configuration.ALSBBindingManagementMBean')

errores = []
for proxyServicePath in proxyServicePaths:
    try:
        sbMBean.enableProxyService(proxyServicePath, False)
        print("Proxy {} desativado com sucesso.".format(proxyServicePath))
    except Exception as e:
        print("Erro ao desativar {}: {}".format(proxyServicePath, str(e)))
        errores.append(proxyServicePath)

if len(proxyServicePaths) > 0:
    sbSessionMBean.activateSession(sessionName)
else:
    print("Nenhum proxy foi desativado.")

if errores:
    print("Os seguintes proxies ainda estão ativos:", errores)
else:
    print("Todos os proxies foram desativados com sucesso.")

disconnect()
exit()
