# IndexSetGetBits Method

| IndexSetGetBits Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Fills the specified array with the indexes encoded as 

            bits. The length of the bits array must be
```csharp
(Capacity + 31)/32
```
.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[IndexSet Class](T_Spotfire_Dxp_Data_IndexSet.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)