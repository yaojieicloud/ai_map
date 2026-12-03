# IndexSetAssign Method (Int32, UInt32)

| IndexSetAssign Method (Int32, UInt32) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Assigns the indexes from the specified array of

            indexes encoded as bits.

            The length of the bits array must be
```csharp
(capacity + 31)/32
```
. Bits outside of capacity in the last array element are ignored.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[IndexSet Class](T_Spotfire_Dxp_Data_IndexSet.md)Assign Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)