# DataRowReaderColumnCollectionItem Property (String)

| DataRowReaderColumnCollectionItem Property (String) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the column with the specified nameNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public DataRowReaderColumn this[ string name ] { get; }
```

##### Parameters
nameType:SystemStringThe name.
##### Return Value
Type:[DataRowReaderColumn](T_Spotfire_Dxp_Data_DataRowReaderColumn.md)The column with the name.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if thenameis the empty string. |
| ArgumentNullException | Thrown if thenameis null. |
| ArgumentException | Thrown if the a column with thenamecould not be found. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataRowReaderColumnCollection Class](T_Spotfire_Dxp_Data_DataRowReaderColumnCollection.md)Item Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)