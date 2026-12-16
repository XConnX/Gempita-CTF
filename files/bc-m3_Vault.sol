// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;
contract Vault {
    // flag disimpan dikodkan supaya tidak jelas di explorer
    string private constant SECRET = "R2VtcGl0YUNURntjMG43cjRjN181MHVyYzNfYzBuNTc0bjdfOGU0MX0=";
    function reveal() public pure returns (string memory) {
        return SECRET; // base64
    }
}