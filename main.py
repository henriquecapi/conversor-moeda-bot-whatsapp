from clients.conversor_service import CoinConversorService
from clients.callmebot_service import CallMeBot

conversor_service = CoinConversorService()
conversion = conversor_service.converter('BTC', 'BRL')

wpp_service = CallMeBot()
wpp_service.send_message(
    message=f'Cotação do Biticoin (BRL): R$ {round(float(conversion), 2)}'
)

conversion = conversor_service.converter('BTC', 'USD')

wpp_service = CallMeBot()
wpp_service.send_message(
    message=f'Cotação do Biticoin (USD): $ {round(float(conversion), 2)}'
)