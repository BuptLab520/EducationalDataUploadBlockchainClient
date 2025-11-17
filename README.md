This README documents the steps required to set up and run the SedSVS system.



## Prerequisites

- **Operating System**: Windows (tested on Windows 10/11)
- **Python Version**: Python 3.7 (required for dependency compatibility)
- **Network**: Ensure no processes occupy ports `8545` (Ganache) and `5001` (IPFS)



## Environment Setup

### 1. Ganache Installation & Configuration

Ganache is a personal Ethereum blockchain for local testing.

#### Step 1: Download & Install Ganache

1. Visit the [Ganache Download Page](https://trufflesuite.com/ganache/) (Truffle Suite official site).
2. Select the **Windows** version and download the installer.
3. Run the installer and follow the on-screen instructions to complete installation.

#### Step 2: Create a Local Test Chain

1. Launch the Ganache application.
2. On the main interface, select **QUICKSTART** (or **NEW WORKSPACE > ETHEREUM** for custom setups) to create a local Ethereum test chain.

#### Step 3: Modify Port & Restart

1. In the Ganache window, go to **SETTINGS > SERVER** (top menu bar).
2. Under `PORT NUMBER`, change the value from the default to `8545`.
3. Keep other settings default (e.g., `HOSTNAME: 127.0.0.1`, `NETWORK ID: 5777`).
4. Click **SAVE AND RESTART** (note: Restarting will reset the blockchain—all existing transactions/contracts will be cleared).

#### Step 4: Get Test Account Mnemonic

1. After restart, go to the **ACCOUNTS** tab.
2. Scroll down to find the `MNEMONIC` section (HD PATH: `m/44'/60'/0'/0/account index`).
3. Save this mnemonic (e.g., `candy maple cake sugar pudding honey rich smooth crumble sweet treat`)—it’s used to access test accounts with pre-funded ETH.



### 2. IPFS Installation & Configuration

IPFS (InterPlanetary File System) is used for distributed file storage.

#### Step 1: Download IPFS

1. Visit the [IPFS Official Download Page](https://dist.ipfs.tech/#kubo) (Kubo is the official IPFS implementation).
2. Download the Windows version: `kubo_v0.34.1_windows-amd64.zip`.

#### Step 2: Extract the ZIP File

1. Right-click the downloaded ZIP file and select **Extract All**.
2. Choose a destination folder (e.g., `C:\IPFS\kubo_v0.34.1`).
3. Verify the extracted files (key files include `ipfs.exe`, `LICENSE`, `README.md`).

#### Step 3: Launch IPFS

1. Navigate to the extracted folder and double-click `ipfs.exe` to start the IPFS daemon.
2. A command prompt window will open—wait for the daemon to initialize (you’ll see logs like "Daemon is ready").

#### Step 4: Access IPFS WebUI

1. Open a browser and visit: `http://127.0.0.1:5001/webui`.
2. Verify the WebUI loads successfully (check "Status" to confirm connection to the IPFS network).



### 3. Install Dependencies

Ensure Python 3.7 is installed, then run the following command to install required libraries:

`python3.7 -m pip install --user -r requirements.txt`



## Run the System

1. **Ensure Background Services Are Running**:
   - Ganache (local Ethereum chain)
   - IPFS Daemon (check via `http://127.0.0.1:5001/webui`)
2. **Start the Application**: `python entry.py`
3. **Verify Startup**:
   - Check the command line for success logs (e.g., "System initialized successfully").
   - If errors occur, confirm ports `8545` and `5001` are not occupied (use `netstat -ano | findstr "8545"` to check).



## Notes

1. **Ganache Reset**: Restarting Ganache will reset the  blockchain—all test transactions and deployed contracts will be lost.  Back up important data before restarting.
2. **IPFS Port Conflict**: If `http://127.0.0.1:5001` is unreachable, check if another process is using port `5001` (kill the process or reconfigure IPFS port via `ipfs config Addresses.API /ip4/127.0.0.1/tcp/5002`).
3. **Python Version**: The system requires Python 3.7—using other versions may cause dependency errors (use `python --version` to check).