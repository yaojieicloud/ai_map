# DataRowReaderColumnCollectionFindAll Method

| DataRowReaderColumnCollectionFindAll Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Find all columns that match the search expression.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataRowReaderColumnCollection Class](T_Spotfire_Dxp_Data_DataRowReaderColumnCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)