// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract MyContract {

    function getCurrentUser() external view returns (address) {
        return msg.sender;
    }

    function sendEther(address payable to) external payable {
        require(msg.value > 0, "Amount must be greater than 0");

        (bool success, ) = to.call{value: msg.value}("");
        require(success, "Transfer failed");
    }

    receive() external payable {}
}
