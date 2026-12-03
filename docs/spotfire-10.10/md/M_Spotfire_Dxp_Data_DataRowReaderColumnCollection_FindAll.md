# DataRowReaderColumnCollectionFindAll Method

| DataRowReaderColumnCollectionFindAll Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Find all columns that match the search expression.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public ICollection<DataRowReaderColumn> FindAll( string searchExpression )
```

##### Parameters
searchExpressionType:SystemStringThe search expression.
##### Return Value
Type:ICollection[DataRowReaderColumn](T_Spotfire_Dxp_Data_DataRowReaderColumn.md)All columns that match the search expression.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if thesearchExpressionis null. |

## Remarks

---
For search syntax see TIBCO Spotfire user manual.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataRowReaderColumnCollection Class](T_Spotfire_Dxp_Data_DataRowReaderColumnCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)