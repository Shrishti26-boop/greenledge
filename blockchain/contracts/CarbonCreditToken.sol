// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "@openzeppelin/contracts/token/ERC20/ERC20.sol";
import "@openzeppelin/contracts/access/Ownable.sol";

/// @title Carbon Credit Token
/// @notice ERC20 representing carbon credits (decimals = 18).
contract CarbonCreditToken is ERC20, Ownable {
    constructor(uint256 initialSupply) ERC20("Carbon Credit Token", "CCT") Ownable(msg.sender) {
        // initialSupply expected in smallest unit (wei-like)
        _mint(msg.sender, initialSupply);
    }

    /// @notice Mint new carbon credits to `to`. `amount` in smallest unit.
    function mint(address to, uint256 amount) public onlyOwner {
        _mint(to, amount);
    }

    /// @notice Burn tokens from caller. `amount` in smallest unit.
    function burn(uint256 amount) public {
        _burn(msg.sender, amount);
    }
}
