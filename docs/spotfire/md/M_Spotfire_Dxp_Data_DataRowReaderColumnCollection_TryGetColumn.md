# DataRowReaderColumnCollectionTryGetColumn Method (DataColumnSignature, DataRowReaderColumn)

| DataRowReaderColumnCollectionTryGetColumn Method (DataColumnSignature, DataRowReaderColumn) | Spotfire 15.1 API Reference |
| --- | --- |
Try to find a column which matches the column signature.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetColumn( DataColumnSignature dataColumnSignature, out DataRowReaderColumn column )
```

##### Parameters
dataColumnSignatureType:[Spotfire.Dxp.DataDataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)The column signature.columnType:[Spotfire.Dxp.DataDataRowReaderColumn](T_Spotfire_Dxp_Data_DataRowReaderColumn.md)Returns the column, the value is undefined

            if the method returns false.
##### Return Value
Type:Booleantrueif a column could be found; otherwisefalse.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataRowReaderColumnCollection Class](T_Spotfire_Dxp_Data_DataRowReaderColumnCollection.md)TryGetColumn Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)