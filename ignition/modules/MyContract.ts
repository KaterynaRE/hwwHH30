import { buildModule } from "@nomicfoundation/hardhat-ignition/modules";

export default buildModule("MyContract", (m) => {
 const myContract = m.contract("MyContract");
 return { myContract };
});