# BinaryLargeObjectCreate Method

| BinaryLargeObjectCreate Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a BinaryLargeObject by reading data from a stream.

            Starts reading binary data from the current position of the stream and stops at the end of the stream. 

            When done, the position in the stream is at the end of the stream.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[BinaryLargeObject Class](T_Spotfire_Dxp_Data_BinaryLargeObject.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)