from dataclasses import dataclass
from executer.local.GorillaFileSystemHandler import GorillaFileSystemHandler
from executer.local.MessageApiHandler import MessageApiHandler
from executer.local.PostingApiHandler import PostingApiHandler
from executer.local.TicketApiHandler import TicketApiHandler
from executer.local.TradingBotHandler import TradingBotHandler
from executer.local.TravelBookingHandler import TravelBookingHandler
from executer.local.VehicleControlHandler import VehicleControlHandler
from executer.local.DSACMHandler import DSACMHandler
from executer.local.TAFCHandler import TAFCHandler
from executer.local.SMHandler import SMHandler
from executer.local.GACHandler import GACHandler
from executer.local.NAMOHandler import NAMOHandler

@dataclass
class ExecuterConfig:
    """
    执行器配置类
    """
    executer_name: str
    executer_handler: type

# 执行器配置映射
EXECUTER_CONFIG_MAPPING = {
    # 本地执行器
    "GorillaFileSystem": ExecuterConfig(
        executer_name="GorillaFileSystem",
        executer_handler=GorillaFileSystemHandler
    ),
    "MessageAPI": ExecuterConfig(
        executer_name="MessageAPI",
        executer_handler=MessageApiHandler
    ),
    "TwitterAPI": ExecuterConfig(
        executer_name="TwitterAPI",
        executer_handler=PostingApiHandler
    ),
    "TicketAPI": ExecuterConfig(
        executer_name="TicketAPI",
        executer_handler=TicketApiHandler
    ),
    "TradingBot": ExecuterConfig(
        executer_name="TradingBot",
        executer_handler=TradingBotHandler
    ),
    "TravelAPI": ExecuterConfig(
        executer_name="TravelAPI",
        executer_handler=TravelBookingHandler
    ),
    "VehicleControlAPI": ExecuterConfig(
        executer_name="VehicleControlAPI",
        executer_handler=VehicleControlHandler
    ),
    "Data Structure & Collection Management": ExecuterConfig(
        executer_name="DSACM",
        executer_handler=DSACMHandler
    ),
    "Type & Format Conversion": ExecuterConfig(
        executer_name="TAFC",
        executer_handler=TAFCHandler
    ),
    "String Manipulation": ExecuterConfig(
        executer_name="SM",
        executer_handler=SMHandler
    ),
    "Generation & Creation": ExecuterConfig(
        executer_name="GAC",
        executer_handler=GACHandler
    ),
    "Numeric & Mathematical Operations": ExecuterConfig(
        executer_name="NAMO",
        executer_handler=NAMOHandler
    ),
}


