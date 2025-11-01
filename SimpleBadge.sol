// SPDX-License-Identifier: MIT
pragma solidity ^0.8.17;

import "@openzeppelin/contracts/token/ERC721/ERC721.sol";
import "@openzeppelin/contracts/access/Ownable.sol";

contract EduVerseBadge is ERC721, Ownable {
    uint256 private _tokenIds;
    mapping(uint256 => string) private _tokenURIs;

    event BadgeMinted(address indexed to, uint256 tokenId, string uri);

    constructor() ERC721("EduVerseBadge", "EDUB") {}

    function mintBadge(address to, string memory uri) public onlyOwner returns (uint256) {
        require(to != address(0), "Invalid address");
        _tokenIds += 1;
        uint256 newId = _tokenIds;
        _safeMint(to, newId);
        _tokenURIs[newId] = uri;
        emit BadgeMinted(to, newId, uri);
        return newId;
    }

    function tokenURI(uint256 tokenId) public view override returns (string memory) {
        return _tokenURIs[tokenId];
    }
}
