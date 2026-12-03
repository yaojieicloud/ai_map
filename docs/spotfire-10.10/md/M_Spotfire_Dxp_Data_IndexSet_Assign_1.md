# IndexSetAssign Method (Int32, UInt32)

| IndexSetAssign Method (Int32, UInt32) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Assigns the indexes from the specified array of

            indexes encoded as bits.

            The length of the bits array must be
```csharp
(capacity + 31)/32
```
. Bits outside of capacity in the last array element are ignored.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[CLSCompliantAttribute(false)] public IndexSet Assign( int capacity, uint[] bits )
```

##### Parameters
capacityType:SystemInt32IndexSet capacitybitsType:SystemUInt32Array of 32-bit words
##### Return Value
Type:[IndexSet](T_Spotfire_Dxp_Data_IndexSet.md)This modified IndexSet
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | If length ofbitsnot equals (capacity+ 31)/32. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[IndexSet Class](T_Spotfire_Dxp_Data_IndexSet.md)Assign Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)