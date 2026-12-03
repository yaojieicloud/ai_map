# DataRowReaderColumnCollectionItem Property (String)

| DataRowReaderColumnCollectionItem Property (String) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the column with the specified nameNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataRowReaderColumnCollection Class](T_Spotfire_Dxp_Data_DataRowReaderColumnCollection.md)Item Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)