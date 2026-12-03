# BinaryLargeObjectCreate Method

| BinaryLargeObjectCreate Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates a BinaryLargeObject by reading data from a stream.

            Starts reading binary data from the current position of the stream and stops at the end of the stream. 

            When done, the position in the stream is at the end of the stream.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static BinaryLargeObject Create( Stream stream )
```

##### Parameters
streamType:System.IOStreamThe input stream.
##### Return Value
Type:[BinaryLargeObject](T_Spotfire_Dxp_Data_BinaryLargeObject.md)The newly created BinaryLargeObject.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if the input stream isnull |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[BinaryLargeObject Class](T_Spotfire_Dxp_Data_BinaryLargeObject.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)