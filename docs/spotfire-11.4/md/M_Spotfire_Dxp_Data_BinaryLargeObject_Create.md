# BinaryLargeObjectCreate Method

| BinaryLargeObjectCreate Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a BinaryLargeObject by reading data from a stream.

            Starts reading binary data from the current position of the stream and stops at the end of the stream. 

            When done, the position in the stream is at the end of the stream.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[BinaryLargeObject Class](T_Spotfire_Dxp_Data_BinaryLargeObject.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)