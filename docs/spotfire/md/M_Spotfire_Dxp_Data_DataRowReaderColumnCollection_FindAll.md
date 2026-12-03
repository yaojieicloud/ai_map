# DataRowReaderColumnCollectionFindAll Method

| DataRowReaderColumnCollectionFindAll Method | Spotfire 15.1 API Reference |
| --- | --- |
Find all columns that match the search expression.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
For search syntax see Spotfire user manual.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataRowReaderColumnCollection Class](T_Spotfire_Dxp_Data_DataRowReaderColumnCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)