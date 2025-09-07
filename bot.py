from web3 import Web3
from web3.exceptions import TransactionNotFound
from eth_account import Account
from aiohttp import ClientResponseError, ClientSession, ClientTimeout, BasicAuth
from aiohttp_socks import ProxyConnector
from datetime import datetime
from colorama import *
import asyncio, random, re, os, pytz

wib = pytz.timezone('Asia/Jakarta')
class EasyNode:
    def __init__(self) -> None:
        self.BASE_API = "https://zevzyzupcazraidfuegn.supabase.co/rest/v1"
        self.RPC_URL = "https://testnet.dplabs-internal.com/"
        self.EXPLORER = "https://testnet.pharosscan.xyz/tx/"
        self.COUNTER = {
            "name": "Counter",
            "description": "A simple contract with increment and decrement functions.",
            "abi": [
                {
                    "inputs": [
                        { "internalType": "address", "name": "_feeCollector", "type": "address" }
                    ],
                    "stateMutability": "payable",
                    "type": "constructor"
                }, 
                {
                    "anonymous": "!1",
                    "inputs": [
                        { "indexed": "!1", "internalType": "uint256", "name": "newCount", "type": "uint256" }
                    ],
                    "name": "CounterDecremented",
                    "type": "event"
                }, 
                {
                    "anonymous": "!1",
                    "inputs": [
                        { "indexed": "!1", "internalType": "uint256", "name": "newCount", "type": "uint256" }
                    ],
                    "name": "CounterIncremented",
                    "type": "event"
                }, 
                {
                    "inputs": [],
                    "name": "decrement",
                    "outputs": [],
                    "stateMutability": "nonpayable",
                    "type": "function"
                }, 
                {
                    "inputs": [],
                    "name": "getCount",
                    "outputs": [
                        { "internalType": "uint256", "name": "", "type": "uint256" }
                    ],
                    "stateMutability": "view",
                    "type": "function"
                }, 
                {
                    "inputs": [],
                    "name": "increment",
                    "outputs": [],
                    "stateMutability": "nonpayable",
                    "type": "function"
                }
            ],
            "bytecode": "0x608060405260405161052438038061052483398181016040528101906100259190610188565b60003411610068576040517f08c379a000000000000000000000000000000000000000000000000000000000815260040161005f90610212565b60405180910390fd5b600034111561011f5760008173ffffffffffffffffffffffffffffffffffffffff163460405161009790610263565b60006040518083038185875af1925050503d80600081146100d4576040519150601f19603f3d011682016040523d82523d6000602084013e6100d9565b606091505b505090508061011d576040517f08c379a0000000000000000000000000000000000000000000000000000000008152600401610114906102c4565b60405180910390fd5b505b506102e4565b600080fd5b600073ffffffffffffffffffffffffffffffffffffffff82169050919050565b60006101558261012a565b9050919050565b6101658161014a565b811461017057600080fd5b50565b6000815190506101828161015c565b92915050565b60006020828403121561019e5761019d610125565b5b60006101ac84828501610173565b91505092915050565b600082825260208201905092915050565b7f4465706c6f796d656e7420726571756972657320612066656500000000000000600082015250565b60006101fc6019836101b5565b9150610207826101c6565b602082019050919050565b6000602082019050818103600083015261022b816101ef565b9050919050565b600081905092915050565b50565b600061024d600083610232565b91506102588261023d565b600082019050919050565b600061026e82610240565b9150819050919050565b7f466565207472616e73666572206661696c656400000000000000000000000000600082015250565b60006102ae6013836101b5565b91506102b982610278565b602082019050919050565b600060208201905081810360008301526102dd816102a1565b9050919050565b610231806102f36000396000f3fe608060405234801561001057600080fd5b50600436106100415760003560e01c80632baeceb714610046578063a87d942c14610050578063d09de08a1461006e575b600080fd5b61004e610078565b005b6100586100ca565b604051610065919061013e565b60405180910390f35b6100766100d3565b005b60008081548092919061008a90610188565b91905055507f1a00a27c962d5410357331e1a8cffff62058bd0161ad624818df31152f1eeb456000546040516100c0919061013e565b60405180910390a1565b60008054905090565b6000808154809291906100e5906101b2565b91905055507f3cf8b50771c17d723f2cb711ca7dadde485b222e13c84ba0730a14093fad6d5c60005460405161011b919061013e565b60405180910390a1565b6000819050919050565b61013881610125565b82525050565b6000602082019050610153600083018461012f565b92915050565b7f4e487b7100000000000000000000000000000000000000000000000000000000600052601160045260246000fd5b600061019382610125565b915060008214156101a7576101a6610159565b5b600182039050919050565b60006101bd82610125565b91507fffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff8214156101f0576101ef610159565b5b60018201905091905056fea2646970667358221220a904483e8562318658cc77a173d5763301e35a6bad183f2203e4565a34da666264736f6c63430008090033",
            "constructor_args": ["0xFdA77B68d08988e91932a3a4ff4D49d4771536f8"]
        }
        self.SIMPLE_TOKEN = {
            "name": "SimpleToken",
            "description": "A standard ERC-20 token contract.",
            "abi": [
                {
                    "inputs": [
                        { "internalType": "string", "name": "_name", "type": "string" }, 
                        { "internalType": "string", "name": "_symbol", "type": "string" }, 
                        { "internalType": "uint8", "name": "_decimals", "type": "uint8" }, 
                        { "internalType": "uint256", "name": "_totalSupply", "type": "uint256" }, 
                        { "internalType": "address", "name": "_feeCollector", "type": "address" }
                    ],
                    "stateMutability": "payable",
                    "type": "constructor"
                }, 
                {
                    "anonymous": "!1",
                    "inputs": [
                        { "indexed": "!0", "internalType": "address", "name": "owner", "type": "address" }, { "indexed": "!0", "internalType": "address", "name": "spender", "type": "address" }, { "indexed": "!1", "internalType": "uint256", "name": "value", "type": "uint256" }
                    ],
                    "name": "Approval",
                    "type": "event"
                }, 
                {
                    "anonymous": "!1",
                    "inputs": [
                        { "indexed": "!0", "internalType": "address", "name": "from", "type": "address" }, { "indexed": "!0", "internalType": "address", "name": "to", "type": "address" }, { "indexed": "!1", "internalType": "uint256", "name": "value", "type": "uint256"
                    }
                    ],
                    "name": "Transfer",
                    "type": "event"
                }, 
                {
                    "inputs": [
                        { "internalType": "address", "name": "", "type": "address" }, { "internalType": "address", "name": "", "type": "address" }
                    ],
                    "name": "allowance",
                    "outputs": [
                        { "internalType": "uint256", "name": "", "type": "uint256" }
                    ],
                    "stateMutability": "view",
                    "type": "function"
                }, 
                {
                    "inputs": [
                        { "internalType": "address", "name": "spender", "type": "address" }, 
                        { "internalType": "uint256", "name": "value", "type": "uint256" }
                    ],
                    "name": "approve",
                    "outputs": [
                        { "internalType": "bool", "name": "", "type": "bool" }
                    ],
                    "stateMutability": "nonpayable",
                    "type": "function"
                }, 
                {
                    "inputs": [
                        { "internalType": "address", "name": "", "type": "address" }
                    ],
                    "name": "balanceOf",
                    "outputs": [
                        { "internalType": "uint256", "name": "", "type": "uint256" }
                    ],
                    "stateMutability": "view",
                    "type": "function"
                }, 
                {
                    "inputs": [],
                    "name": "decimals",
                    "outputs": [
                        { "internalType": "uint8", "name": "", "type": "uint8" }
                    ],
                    "stateMutability": "view",
                    "type": "function"
                }, 
                {
                    "inputs": [],
                    "name": "name",
                    "outputs": [
                        { "internalType": "string", "name": "", "type": "string" }
                    ],
                    "stateMutability": "view",
                    "type": "function"
                }, 
                {
                    "inputs": [],
                    "name": "symbol",
                    "outputs": [
                        { "internalType": "string", "name": "", "type": "string" }
                    ],
                    "stateMutability": "view",
                    "type": "function"
                }, 
                {
                    "inputs": [],
                    "name": "totalSupply",
                    "outputs": [
                        { "internalType": "uint256", "name": "", "type": "uint256" }
                    ],
                    "stateMutability": "view",
                    "type": "function"
                }, 
                {
                    "inputs": [
                        { "internalType": "address", "name": "to", "type": "address" }, { "internalType": "uint256", "name": "value", "type": "uint256" }
                    ],
                    "name": "transfer",
                    "outputs": [
                        { "internalType": "bool", "name": "", "type": "bool" }
                    ],
                    "stateMutability": "nonpayable",
                    "type": "function"
                }, 
                {
                    "inputs": [
                        { "internalType": "address", "name": "from", "type": "address" }, { "internalType": "address", "name": "to", "type": "address" }, { "internalType": "uint256", "name": "value", "type": "uint256" }
                    ],
                    "name": "transferFrom",
                    "outputs": [
                        { "internalType": "bool", "name": "", "type": "bool" }
                    ],
                    "stateMutability": "nonpayable",
                    "type": "function"
                }
            ],
            "bytecode": "0x608060405260405162001580380380620015808339818101604052810190620000299190620004fc565b600034116200006f576040517f08c379a0000000000000000000000000000000000000000000000000000000008152600401620000669062000623565b60405180910390fd5b60003411156200012e5760008173ffffffffffffffffffffffffffffffffffffffff1634604051620000a1906200067a565b60006040518083038185875af1925050503d8060008114620000e0576040519150601f19603f3d011682016040523d82523d6000602084013e620000e5565b606091505b50509050806200012c576040517f08c379a00000000000000000000000000000000000000000000000000000000081526004016200012390620006e1565b60405180910390fd5b505b846000908051906020019062000146929190620001d1565b5083600190805190602001906200015f929190620001d1565b5082600260006101000a81548160ff021916908360ff1602179055508160038190555081600460003373ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff16815260200190815260200160002081905550505050505062000768565b828054620001df9062000732565b90600052602060002090601f0160209004810192826200020357600085556200024f565b82601f106200021e57805160ff19168380011785556200024f565b828001600101855582156200024f579182015b828111156200024e57825182559160200191906001019062000231565b5b5090506200025e919062000262565b5090565b5b808211156200027d57600081600090555060010162000263565b5090565b6000604051905090565b600080fd5b600080fd5b600080fd5b600080fd5b6000601f19601f8301169050919050565b7f4e487b7100000000000000000000000000000000000000000000000000000000600052604160045260246000fd5b620002ea826200029f565b810181811067ffffffffffffffff821117156200030c576200030b620002b0565b5b80604052505050565b60006200032162000281565b90506200032f8282620002df565b919050565b600067ffffffffffffffff821115620003525762000351620002b0565b5b6200035d826200029f565b9050602081019050919050565b60005b838110156200038a5780820151818401526020810190506200036d565b838111156200039a576000848401525b50505050565b6000620003b7620003b18462000334565b62000315565b905082815260208101848484011115620003d657620003d56200029a565b5b620003e38482856200036a565b509392505050565b600082601f83011262000403576200040262000295565b5b815162000415848260208601620003a0565b91505092915050565b600060ff82169050919050565b62000436816200041e565b81146200044257600080fd5b50565b60008151905062000456816200042b565b92915050565b6000819050919050565b62000471816200045c565b81146200047d57600080fd5b50565b600081519050620004918162000466565b92915050565b600073ffffffffffffffffffffffffffffffffffffffff82169050919050565b6000620004c48262000497565b9050919050565b620004d681620004b7565b8114620004e257600080fd5b50565b600081519050620004f681620004cb565b92915050565b600080600080600060a086880312156200051b576200051a6200028b565b5b600086015167ffffffffffffffff8111156200053c576200053b62000290565b5b6200054a88828901620003eb565b955050602086015167ffffffffffffffff8111156200056e576200056d62000290565b5b6200057c88828901620003eb565b94505060406200058f8882890162000445565b9350506060620005a28882890162000480565b9250506080620005b588828901620004e5565b9150509295509295909350565b600082825260208201905092915050565b7f4465706c6f796d656e7420726571756972657320612066656500000000000000600082015250565b60006200060b601983620005c2565b91506200061882620005d3565b602082019050919050565b600060208201905081810360008301526200063e81620005fc565b9050919050565b600081905092915050565b50565b60006200066260008362000645565b91506200066f8262000650565b600082019050919050565b6000620006878262000653565b9150819050919050565b7f466565207472616e73666572206661696c656400000000000000000000000000600082015250565b6000620006c9601383620005c2565b9150620006d68262000691565b602082019050919050565b60006020820190508181036000830152620006fc81620006ba565b9050919050565b7f4e487b7100000000000000000000000000000000000000000000000000000000600052602260045260246000fd5b600060028204905060018216806200074b57607f821691505b6020821081141562000762576200076162000703565b5b50919050565b610e0880620007786000396000f3fe608060405234801561001057600080fd5b50600436106100935760003560e01c8063313ce56711610066578063313ce5671461013457806370a082311461015257806395d89b4114610182578063a9059cbb146101a0578063dd62ed3e146101d057610093565b806306fdde0314610098578063095ea7b3146100b657806318160ddd146100e657806323b872dd14610104575b600080fd5b6100a0610200565b6040516100ad919061098e565b60405180910390f35b6100d060048036038101906100cb9190610a49565b61028e565b6040516100dd9190610aa4565b60405180910390f35b6100ee610380565b6040516100fb9190610ace565b60405180910390f35b61011e60048036038101906101199190610ae9565b610386565b60405161012b9190610aa4565b60405180910390f35b61013c610678565b6040516101499190610b58565b60405180910390f35b61016c60048036038101906101679190610b73565b61068b565b6040516101799190610ace565b60405180910390f35b61018a6106a3565b604051610197919061098e565b60405180910390f35b6101ba60048036038101906101b59190610a49565b610731565b6040516101c79190610aa4565b60405180910390f35b6101ea60048036038101906101e59190610ba0565b6108d0565b6040516101f79190610ace565b60405180910390f35b6000805461020d90610c0f565b80601f016020809104026020016040519081016040528092919081815260200182805461023990610c0f565b80156102865780601f1061025b57610100808354040283529160200191610286565b820191906000526020600020905b81548152906001019060200180831161026957829003601f168201915b505050505081565b600081600560003373ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff16815260200190815260200160002060008573ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff168152602001908152602001600020819055508273ffffffffffffffffffffffffffffffffffffffff163373ffffffffffffffffffffffffffffffffffffffff167f8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b9258460405161036e9190610ace565b60405180910390a36001905092915050565b60035481565b600081600460008673ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff16815260200190815260200160002054101561040a576040517f08c379a000000000000000000000000000000000000000000000000000000000815260040161040190610c8d565b60405180910390fd5b81600560008673ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff16815260200190815260200160002060003373ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff1681526020019081526020016000205410156104c9576040517f08c379a00000000000000000000000000000000000000000000000000000000081526004016104c090610cf9565b60405180910390fd5b81600460008673ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff16815260200190815260200160002060008282546105189190610d48565b9250508190555081600460008573ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff168152602001908152602001600020600082825461056e9190610d7c565b9250508190555081600560008673ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff16815260200190815260200160002060003373ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff16815260200190815260200160002060008282546106019190610d48565b925050819055508273ffffffffffffffffffffffffffffffffffffffff168473ffffffffffffffffffffffffffffffffffffffff167fddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef846040516106659190610ace565b60405180910390a3600190509392505050565b600260009054906101000a900460ff1681565b60046020528060005260406000206000915090505481565b600180546106b090610c0f565b80601f01602080910402602001604051908101604052809291908181526020018280546106dc90610c0f565b80156107295780601f106106fe57610100808354040283529160200191610729565b820191906000526020600020905b81548152906001019060200180831161070c57829003601f168201915b505050505081565b600081600460003373ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff1681526020019081526020016000205410156107b5576040517f08c379a00000000000000000000000000000000000000000000000000000000081526004016107ac90610c8d565b60405180910390fd5b81600460003373ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff16815260200190815260200160002060008282546108049190610d48565b9250508190555081600460008573ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff168152602001908152602001600020600082825461085a9190610d7c565b925050819055508273ffffffffffffffffffffffffffffffffffffffff163373ffffffffffffffffffffffffffffffffffffffff167fddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef846040516108be9190610ace565b60405180910390a36001905092915050565b6005602052816000526040600020602052806000526040600020600091509150505481565b600081519050919050565b600082825260208201905092915050565b60005b8381101561092f578082015181840152602081019050610914565b8381111561093e576000848401525b50505050565b6000601f19601f8301169050919050565b6000610960826108f5565b61096a8185610900565b935061097a818560208601610911565b61098381610944565b840191505092915050565b600060208201905081810360008301526109a88184610955565b905092915050565b600080fd5b600073ffffffffffffffffffffffffffffffffffffffff82169050919050565b60006109e0826109b5565b9050919050565b6109f0816109d5565b81146109fb57600080fd5b50565b600081359050610a0d816109e7565b92915050565b6000819050919050565b610a2681610a13565b8114610a3157600080fd5b50565b600081359050610a4381610a1d565b92915050565b60008060408385031215610a6057610a5f6109b0565b5b6000610a6e858286016109fe565b9250506020610a7f85828601610a34565b9150509250929050565b60008115159050919050565b610a9e81610a89565b82525050565b6000602082019050610ab96000830184610a95565b92915050565b610ac881610a13565b82525050565b6000602082019050610ae36000830184610abf565b92915050565b600080600060608486031215610b0257610b016109b0565b5b6000610b10868287016109fe565b9350506020610b21868287016109fe565b9250506040610b3286828701610a34565b9150509250925092565b600060ff82169050919050565b610b5281610b3c565b82525050565b6000602082019050610b6d6000830184610b49565b92915050565b600060208284031215610b8957610b886109b0565b5b6000610b97848285016109fe565b91505092915050565b60008060408385031215610bb757610bb66109b0565b5b6000610bc5858286016109fe565b9250506020610bd6858286016109fe565b9150509250929050565b7f4e487b7100000000000000000000000000000000000000000000000000000000600052602260045260246000fd5b60006002820490506001821680610c2757607f821691505b60208210811415610c3b57610c3a610be0565b5b50919050565b7f496e73756666696369656e742062616c616e6365000000000000000000000000600082015250565b6000610c77601483610900565b9150610c8282610c41565b602082019050919050565b60006020820190508181036000830152610ca681610c6a565b9050919050565b7f496e73756666696369656e7420616c6c6f77616e636500000000000000000000600082015250565b6000610ce3601683610900565b9150610cee82610cad565b602082019050919050565b60006020820190508181036000830152610d1281610cd6565b9050919050565b7f4e487b7100000000000000000000000000000000000000000000000000000000600052601160045260246000fd5b6000610d5382610a13565b9150610d5e83610a13565b925082821015610d7157610d70610d19565b5b828203905092915050565b6000610d8782610a13565b9150610d9283610a13565b9250827fffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff03821115610dc757610dc6610d19565b5b82820190509291505056fea2646970667358221220a273d8a8f1e8ba9fd3f3b57a5294c66ad8a03a24e65e2ce332ae328efb3c790264736f6c63430008090033",
            "constructor_args": ["My Token", "MTK", 18, 1000000000000000000000000, "0xFdA77B68d08988e91932a3a4ff4D49d4771536f8"]
        }
        self.proxies = []
        self.proxy_index = 0
        self.account_proxies = {}
        self.deploy_count = 0

    def clear_terminal(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def log(self, message):
        print(
            f"{Fore.CYAN + Style.BRIGHT}[ {datetime.now().astimezone(wib).strftime('%x %X %Z')} ]{Style.RESET_ALL}"
            f"{Fore.WHITE + Style.BRIGHT} | {Style.RESET_ALL}{message}",
            flush=True
        )

    def welcome(self):
        print(
            f"""
        {Fore.GREEN + Style.BRIGHT}Easy Node {Fore.BLUE + Style.BRIGHT}Auto BOT
            """
            f"""
        {Fore.GREEN + Style.BRIGHT}Rey? {Fore.YELLOW + Style.BRIGHT}<INI WATERMARK>
            """
        )

    def format_seconds(self, seconds):
        hours, remainder = divmod(seconds, 3600)
        minutes, seconds = divmod(remainder, 60)
        return f"{int(hours):02}:{int(minutes):02}:{int(seconds):02}"
    
    async def load_proxies(self):
        filename = "proxy.txt"
        try:
            if not os.path.exists(filename):
                self.log(f"{Fore.RED + Style.BRIGHT}File {filename} Not Found.{Style.RESET_ALL}")
                return
            with open(filename, 'r') as f:
                self.proxies = [line.strip() for line in f.read().splitlines() if line.strip()]
            
            if not self.proxies:
                self.log(f"{Fore.RED + Style.BRIGHT}No Proxies Found.{Style.RESET_ALL}")
                return

            self.log(
                f"{Fore.GREEN + Style.BRIGHT}Proxies Total  : {Style.RESET_ALL}"
                f"{Fore.WHITE + Style.BRIGHT}{len(self.proxies)}{Style.RESET_ALL}"
            )
        
        except Exception as e:
            self.log(f"{Fore.RED + Style.BRIGHT}Failed To Load Proxies: {e}{Style.RESET_ALL}")
            self.proxies = []

    def check_proxy_schemes(self, proxies):
        schemes = ["http://", "https://", "socks4://", "socks5://"]
        if any(proxies.startswith(scheme) for scheme in schemes):
            return proxies
        return f"http://{proxies}"

    def get_next_proxy_for_account(self, account):
        if account not in self.account_proxies:
            if not self.proxies:
                return None
            proxy = self.check_proxy_schemes(self.proxies[self.proxy_index])
            self.account_proxies[account] = proxy
            self.proxy_index = (self.proxy_index + 1) % len(self.proxies)
        return self.account_proxies[account]

    def rotate_proxy_for_account(self, account):
        if not self.proxies:
            return None
        proxy = self.check_proxy_schemes(self.proxies[self.proxy_index])
        self.account_proxies[account] = proxy
        self.proxy_index = (self.proxy_index + 1) % len(self.proxies)
        return proxy
    
    def build_proxy_config(self, proxy=None):
        if not proxy:
            return None, None, None

        if proxy.startswith("socks"):
            connector = ProxyConnector.from_url(proxy)
            return connector, None, None

        elif proxy.startswith("http"):
            match = re.match(r"http://(.*?):(.*?)@(.*)", proxy)
            if match:
                username, password, host_port = match.groups()
                clean_url = f"http://{host_port}"
                auth = BasicAuth(username, password)
                return None, clean_url, auth
            else:
                return None, proxy, None

        raise Exception("Unsupported Proxy Type.")
    
    def generate_address(self, account: str):
        try:
            account = Account.from_key(account)
            address = account.address
            
            return address
        except Exception as e:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}Status  :{Style.RESET_ALL}"
                f"{Fore.RED+Style.BRIGHT} Generate Address Failed {Style.RESET_ALL}"
                f"{Fore.MAGENTA+Style.BRIGHT}-{Style.RESET_ALL}"
                f"{Fore.YELLOW+Style.BRIGHT} {str(e)} {Style.RESET_ALL}                  "
            )
            return None
        
    def mask_account(self, account):
        try:
            mask_account = account[:6] + '*' * 6 + account[-6:]
            return mask_account
        except Exception as e:
            return None
        
    async def get_web3_with_check(self, address: str, use_proxy: bool, retries=3, timeout=60):
        request_kwargs = {"timeout": timeout}

        proxy = self.get_next_proxy_for_account(address) if use_proxy else None

        if use_proxy and proxy:
            request_kwargs["proxies"] = {"http": proxy, "https": proxy}

        for attempt in range(retries):
            try:
                web3 = Web3(Web3.HTTPProvider(self.RPC_URL, request_kwargs=request_kwargs))
                web3.eth.get_block_number()
                return web3
            except Exception as e:
                if attempt < retries - 1:
                    await asyncio.sleep(3)
                    continue
                raise Exception(f"Failed to Connect to RPC: {str(e)}")
            
    async def get_token_balance(self, address: str, use_proxy: bool):
        try:
            web3 = await self.get_web3_with_check(address, use_proxy)
            balance = web3.eth.get_balance(address)
            token_balance = web3.from_wei(balance, "ether")

            return token_balance
        except Exception as e:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Message  :{Style.RESET_ALL}"
                f"{Fore.RED+Style.BRIGHT} {str(e)} {Style.RESET_ALL}"
            )
            return None
        
    async def send_raw_transaction_with_retries(self, account, web3, tx, retries=5):
        for attempt in range(retries):
            try:
                signed_tx = web3.eth.account.sign_transaction(tx, account)
                raw_tx = web3.eth.send_raw_transaction(signed_tx.raw_transaction)
                tx_hash = web3.to_hex(raw_tx)
                return tx_hash
            except TransactionNotFound:
                pass
            except Exception as e:
                self.log(
                    f"{Fore.CYAN + Style.BRIGHT}   Message  :{Style.RESET_ALL}"
                    f"{Fore.YELLOW + Style.BRIGHT} [Attempt {attempt + 1}] Send TX Error: {str(e)} {Style.RESET_ALL}"
                )
            await asyncio.sleep(2 ** attempt)
        raise Exception("Transaction Hash Not Found After Maximum Retries")

    async def wait_for_receipt_with_retries(self, web3, tx_hash, retries=5):
        for attempt in range(retries):
            try:
                receipt = await asyncio.to_thread(web3.eth.wait_for_transaction_receipt, tx_hash, timeout=300)
                return receipt
            except TransactionNotFound:
                pass
            except Exception as e:
                self.log(
                    f"{Fore.CYAN + Style.BRIGHT}   Message  :{Style.RESET_ALL}"
                    f"{Fore.YELLOW + Style.BRIGHT} [Attempt {attempt + 1}] Wait for Receipt Error: {str(e)} {Style.RESET_ALL}"
                )
            await asyncio.sleep(2 ** attempt)
        raise Exception("Transaction Receipt Not Found After Maximum Retries")

    async def perform_counter_deploy(self, account: str, address: str, use_proxy: bool):
        try:
            web3 = await self.get_web3_with_check(address, use_proxy)

            amount = web3.to_wei(0.02, "ether")

            token_contract = web3.eth.contract(abi=self.COUNTER["abi"], bytecode=self.COUNTER["bytecode"])

            deploy_data = token_contract.constructor(*self.COUNTER["constructor_args"])
            estimated_gas = deploy_data.estimate_gas({"from": address, "value": amount})

            max_priority_fee = web3.to_wei(1, "gwei")
            max_fee = max_priority_fee

            deploy_tx = deploy_data.build_transaction({
                "from": address,
                "value": amount,
                "gas": int(estimated_gas * 1.2),
                "maxFeePerGas": int(max_fee),
                "maxPriorityFeePerGas": int(max_priority_fee),
                "nonce": web3.eth.get_transaction_count(address, "pending"),
                "chainId": web3.eth.chain_id,
            })

            tx_hash = await self.send_raw_transaction_with_retries(account, web3, deploy_tx)
            receipt = await self.wait_for_receipt_with_retries(web3, tx_hash)
            contract_address = receipt.contractAddress
            block_number = receipt.blockNumber

            return tx_hash, block_number, contract_address
        except Exception as e:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Message  :{Style.RESET_ALL}"
                f"{Fore.RED+Style.BRIGHT} {str(e)} {Style.RESET_ALL}"
            )
            return None, None, None
        
    async def perform_simple_token_deploy(self, account: str, address: str, use_proxy: bool):
        try:
            web3 = await self.get_web3_with_check(address, use_proxy)

            amount = web3.to_wei(0.02, "ether")

            token_contract = web3.eth.contract(abi=self.SIMPLE_TOKEN["abi"], bytecode=self.SIMPLE_TOKEN["bytecode"])

            deploy_data = token_contract.constructor(*self.SIMPLE_TOKEN["constructor_args"])
            estimated_gas = deploy_data.estimate_gas({"from": address, "value": amount})

            max_priority_fee = web3.to_wei(1, "gwei")
            max_fee = max_priority_fee

            deploy_tx = deploy_data.build_transaction({
                "from": address,
                "value": amount,
                "gas": int(estimated_gas * 1.2),
                "maxFeePerGas": int(max_fee),
                "maxPriorityFeePerGas": int(max_priority_fee),
                "nonce": web3.eth.get_transaction_count(address, "pending"),
                "chainId": web3.eth.chain_id,
            })

            tx_hash = await self.send_raw_transaction_with_retries(account, web3, deploy_tx)
            receipt = await self.wait_for_receipt_with_retries(web3, tx_hash)
            contract_address = receipt.contractAddress
            block_number = receipt.blockNumber

            return tx_hash, block_number, contract_address
        except Exception as e:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Message  :{Style.RESET_ALL}"
                f"{Fore.RED+Style.BRIGHT} {str(e)} {Style.RESET_ALL}"
            )
            return None, None, None
    
    async def print_timer(self):
        for remaining in range(random.randint(5, 10), 0, -1):
            print(
                f"{Fore.CYAN + Style.BRIGHT}[ {datetime.now().astimezone(wib).strftime('%x %X %Z')} ]{Style.RESET_ALL}"
                f"{Fore.WHITE + Style.BRIGHT} | {Style.RESET_ALL}"
                f"{Fore.BLUE + Style.BRIGHT}Wait For{Style.RESET_ALL}"
                f"{Fore.WHITE + Style.BRIGHT} {remaining} {Style.RESET_ALL}"
                f"{Fore.BLUE + Style.BRIGHT}Seconds For Next Tx...{Style.RESET_ALL}",
                end="\r",
                flush=True
            )
            await asyncio.sleep(1)
    
    def print_deploy_question(self):
        while True:
            try:
                deploy_count = int(input(f"{Fore.YELLOW + Style.BRIGHT}Enter Deploy Count -> {Style.RESET_ALL}").strip())
                if deploy_count > 0:
                    self.deploy_count = deploy_count
                    break
                else:
                    print(f"{Fore.RED + Style.BRIGHT}Please enter positive number.{Style.RESET_ALL}")
            except ValueError:
                print(f"{Fore.RED + Style.BRIGHT}Invalid input. Enter a number.{Style.RESET_ALL}")

    def print_question(self):
        while True:
            try:
                print(f"{Fore.GREEN + Style.BRIGHT}Select Option:{Style.RESET_ALL}")
                print(f"{Fore.WHITE + Style.BRIGHT}1. Counter Deploy{Style.RESET_ALL}")
                print(f"{Fore.WHITE + Style.BRIGHT}2. Simple Token Deploy{Style.RESET_ALL}")
                print(f"{Fore.WHITE + Style.BRIGHT}3. Run All Features{Style.RESET_ALL}")
                option = int(input(f"{Fore.BLUE + Style.BRIGHT}Choose [1/2/3 -> {Style.RESET_ALL}").strip())

                if option in [1, 2, 3]:
                    option_type = (
                        "Counter Deploy" if option == 1 else 
                        "Simple Token Deploy" if option == 2 else 
                        "Run All Features"
                    )
                    print(f"{Fore.GREEN + Style.BRIGHT}{option_type} Selected.{Style.RESET_ALL}")
                    self.print_deploy_question()
                    break
                else:
                    print(f"{Fore.RED + Style.BRIGHT}Please enter either 1, 2, or 3.{Style.RESET_ALL}")
            except ValueError:
                print(f"{Fore.RED + Style.BRIGHT}Invalid input. Enter a number (1, 2, or 3).{Style.RESET_ALL}")

        while True:
            try:
                print(f"{Fore.WHITE + Style.BRIGHT}1. Run With Proxy{Style.RESET_ALL}")
                print(f"{Fore.WHITE + Style.BRIGHT}2. Run Without Proxy{Style.RESET_ALL}")
                proxy_choice = int(input(f"{Fore.BLUE + Style.BRIGHT}Choose [1/2] -> {Style.RESET_ALL}").strip())

                if proxy_choice in [1, 2]:
                    proxy_type = (
                        "With" if proxy_choice == 1 else 
                        "Without"
                    )
                    print(f"{Fore.GREEN + Style.BRIGHT}Run {proxy_type} Proxy Selected.{Style.RESET_ALL}")
                    break
                else:
                    print(f"{Fore.RED + Style.BRIGHT}Please enter either 1 or 2.{Style.RESET_ALL}")
            except ValueError:
                print(f"{Fore.RED + Style.BRIGHT}Invalid input. Enter a number (1 or 2).{Style.RESET_ALL}")

        rotate_proxy = False
        if proxy_choice == 1:
            while True:
                rotate_proxy = input(f"{Fore.BLUE + Style.BRIGHT}Rotate Invalid Proxy? [y/n] -> {Style.RESET_ALL}").strip()

                if rotate_proxy in ["y", "n"]:
                    rotate_proxy = rotate_proxy == "y"
                    break
                else:
                    print(f"{Fore.RED + Style.BRIGHT}Invalid input. Enter 'y' or 'n'.{Style.RESET_ALL}")

        return option, proxy_choice, rotate_proxy
    
    async def check_connection(self, proxy_url=None):
        connector, proxy, proxy_auth = self.build_proxy_config(proxy_url)
        try:
            async with ClientSession(connector=connector, timeout=ClientTimeout(total=30)) as session:
                async with session.get(url="https://api.ipify.org?format=json", proxy=proxy, proxy_auth=proxy_auth) as response:
                    response.raise_for_status()
                    return True
        except (Exception, ClientResponseError) as e:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}Status  :{Style.RESET_ALL}"
                f"{Fore.RED+Style.BRIGHT} Connection Not 200 OK {Style.RESET_ALL}"
                f"{Fore.MAGENTA+Style.BRIGHT}-{Style.RESET_ALL}"
                f"{Fore.YELLOW+Style.BRIGHT} {str(e)} {Style.RESET_ALL}"
            )
            return None
        
    async def process_check_connection(self, address: str, use_proxy: bool, rotate_proxy: bool):
        while True:
            proxy = self.get_next_proxy_for_account(address) if use_proxy else None
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}Proxy   :{Style.RESET_ALL}"
                f"{Fore.WHITE + Style.BRIGHT} {proxy} {Style.RESET_ALL}"
            )

            is_valid = await self.check_connection(proxy)
            if not is_valid:
                if rotate_proxy:
                    proxy = self.rotate_proxy_for_account(address)
                    await asyncio.sleep(1)
                    continue

                return False
            
            return True
    
    async def process_perform_counter_deploy(self, account: str, address: str, use_proxy: bool):
        tx_hash, block_number, contract_address = await self.perform_counter_deploy(account, address, use_proxy)
        if tx_hash and block_number and contract_address:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Status   :{Style.RESET_ALL}"
                f"{Fore.GREEN+Style.BRIGHT} Success {Style.RESET_ALL}                                   "
            )
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Contract :{Style.RESET_ALL}"
                f"{Fore.BLUE+Style.BRIGHT} {contract_address} {Style.RESET_ALL}"
            )
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Block    :{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {block_number} {Style.RESET_ALL}"
            )
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Tx Hash  :{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {tx_hash} {Style.RESET_ALL}"
            )
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Explorer :{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {self.EXPLORER}{tx_hash} {Style.RESET_ALL}"
            )
        else:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Status   :{Style.RESET_ALL}"
                f"{Fore.RED+Style.BRIGHT} Perform On-Chain Failed {Style.RESET_ALL}"
            )
    
    async def process_perform_simple_token_deploy(self, account: str, address: str, use_proxy: bool):
        tx_hash, block_number, contract_address = await self.perform_simple_token_deploy(account, address, use_proxy)
        if tx_hash and block_number and contract_address:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Status   :{Style.RESET_ALL}"
                f"{Fore.GREEN+Style.BRIGHT} Success {Style.RESET_ALL}                                   "
            )
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Contract :{Style.RESET_ALL}"
                f"{Fore.BLUE+Style.BRIGHT} {contract_address} {Style.RESET_ALL}"
            )
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Block    :{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {block_number} {Style.RESET_ALL}"
            )
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Tx Hash  :{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {tx_hash} {Style.RESET_ALL}"
            )
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Explorer :{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {self.EXPLORER}{tx_hash} {Style.RESET_ALL}"
            )
        else:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Status   :{Style.RESET_ALL}"
                f"{Fore.RED+Style.BRIGHT} Perform On-Chain Failed {Style.RESET_ALL}"
            )

    async def process_perform_deploys(self, account: str, address: str, use_proxy: bool, deploy_type: str):
        self.log(
            f"{Fore.CYAN + Style.BRIGHT}Deploy  :{Style.RESET_ALL}"
            f"{Fore.GREEN + Style.BRIGHT} {deploy_type} {Style.RESET_ALL}                                   "
        )
        for i in range(self.deploy_count):
            self.log(
                f"{Fore.GREEN+Style.BRIGHT} ● {Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT}{i+1}{Style.RESET_ALL}"
                f"{Fore.MAGENTA+Style.BRIGHT} Of {Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT}{self.deploy_count}{Style.RESET_ALL}                                   "
            )

            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Amount   :{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} 0.02 PHRS {Style.RESET_ALL}"
            )

            balance = await self.get_token_balance(address, use_proxy)

            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Balance  :{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {balance} PHRS {Style.RESET_ALL}"
            )

            if balance is None:
                self.log(
                    f"{Fore.CYAN+Style.BRIGHT}   Status   :{Style.RESET_ALL}"
                    f"{Fore.YELLOW+Style.BRIGHT} Fetch PHRS Token Balance Failed {Style.RESET_ALL}"
                )
                continue
            
            if balance < 0.02:
                self.log(
                    f"{Fore.CYAN+Style.BRIGHT}   Status   :{Style.RESET_ALL}"
                    f"{Fore.YELLOW+Style.BRIGHT} Insufficient PHRS Token Balance {Style.RESET_ALL}"
                )
                return
            
            if deploy_type == "Counter":
                await self.process_perform_counter_deploy(account, address, use_proxy)
            elif deploy_type == "Simple Token":
                await self.process_perform_simple_token_deploy(account, address, use_proxy)

            await self.print_timer()

    async def process_accounts(self, account: str, address: str, option: int, use_proxy: bool, rotate_proxy: bool):
        is_valid = await self.process_check_connection(address, use_proxy, rotate_proxy)
        if is_valid:

            if option == 1:
                self.log(
                    f"{Fore.CYAN + Style.BRIGHT}Option  :{Style.RESET_ALL}"
                    f"{Fore.BLUE + Style.BRIGHT} Counter Deploy {Style.RESET_ALL}"
                )
                await self.process_perform_deploys(account, address, use_proxy, "Counter")

            elif option == 2:
                self.log(
                    f"{Fore.CYAN + Style.BRIGHT}Option  :{Style.RESET_ALL}"
                    f"{Fore.BLUE + Style.BRIGHT} Simple Token Deploy {Style.RESET_ALL}"
                )
                await self.process_perform_deploys(account, address, use_proxy, "Simple Token")

            else:
                self.log(
                    f"{Fore.CYAN + Style.BRIGHT}Option  :{Style.RESET_ALL}"
                    f"{Fore.BLUE + Style.BRIGHT} Run All Features {Style.RESET_ALL}"
                )
                await self.process_perform_deploys(account, address, use_proxy, "Counter")
                await self.process_perform_deploys(account, address, use_proxy, "Simple Token")

    async def main(self):
        try:
            with open('accounts.txt', 'r') as file:
                accounts = [line.strip() for line in file if line.strip()]

            option, proxy_choice, rotate_proxy = self.print_question()

            use_proxy = True if proxy_choice == 1 else False

            while True:
                self.clear_terminal()
                self.welcome()
                self.log(
                    f"{Fore.GREEN + Style.BRIGHT}Account's Total: {Style.RESET_ALL}"
                    f"{Fore.WHITE + Style.BRIGHT}{len(accounts)}{Style.RESET_ALL}"
                )

                if use_proxy:
                    await self.load_proxies()
                
                separator = "=" * 25
                for account in accounts:
                    if account:
                        address = self.generate_address(account)

                        self.log(
                            f"{Fore.CYAN + Style.BRIGHT}{separator}[{Style.RESET_ALL}"
                            f"{Fore.WHITE + Style.BRIGHT} {self.mask_account(address)} {Style.RESET_ALL}"
                            f"{Fore.CYAN + Style.BRIGHT}]{separator}{Style.RESET_ALL}"
                        )

                        if not address:
                            self.log(
                                f"{Fore.CYAN + Style.BRIGHT}Status  :{Style.RESET_ALL}"
                                f"{Fore.RED + Style.BRIGHT} Invalid Private Key or Library Version Not Supported {Style.RESET_ALL}"
                            )
                            continue

                        await self.process_accounts(account, address, option, use_proxy, rotate_proxy)
                        await asyncio.sleep(3)

                self.log(f"{Fore.CYAN + Style.BRIGHT}={Style.RESET_ALL}"*72)
                seconds = 24 * 60 * 60
                while seconds > 0:
                    formatted_time = self.format_seconds(seconds)
                    print(
                        f"{Fore.CYAN+Style.BRIGHT}[ Wait for{Style.RESET_ALL}"
                        f"{Fore.WHITE+Style.BRIGHT} {formatted_time} {Style.RESET_ALL}"
                        f"{Fore.CYAN+Style.BRIGHT}... ]{Style.RESET_ALL}"
                        f"{Fore.WHITE+Style.BRIGHT} | {Style.RESET_ALL}"
                        f"{Fore.BLUE+Style.BRIGHT}All Accounts Have Been Processed.{Style.RESET_ALL}",
                        end="\r"
                    )
                    await asyncio.sleep(1)
                    seconds -= 1

        except FileNotFoundError:
            self.log(f"{Fore.RED}File 'accounts.txt' Not Found.{Style.RESET_ALL}")
            return
        except Exception as e:
            self.log(f"{Fore.RED+Style.BRIGHT}Error: {e}{Style.RESET_ALL}")
            raise e

if __name__ == "__main__":
    try:
        bot = EasyNode()
        asyncio.run(bot.main())
    except KeyboardInterrupt:
        print(
            f"{Fore.CYAN + Style.BRIGHT}[ {datetime.now().astimezone(wib).strftime('%x %X %Z')} ]{Style.RESET_ALL}"
            f"{Fore.WHITE + Style.BRIGHT} | {Style.RESET_ALL}"
            f"{Fore.RED + Style.BRIGHT}[ EXIT ] Easy Node - BOT{Style.RESET_ALL}                                       "                              
        )