# IndexSetGetBits Method

| IndexSetGetBits Method | Spotfire 15.1 API Reference |
| --- | --- |
Fills the specified array with the indexes encoded as 

            bits. The length of the bits array must be
```csharp
(Capacity + 31)/32
```
.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[CLSCompliantAttribute(false)] public void GetBits( uint[] bits )
```

##### Parameters
bitsType:SystemUInt32Array of 32-bit words
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | If length ofbitsnot equals ([Capacity](P_Spotfire_Dxp_Data_IndexSet_Capacity.md)+ 31)/32. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[IndexSet Class](T_Spotfire_Dxp_Data_IndexSet.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)