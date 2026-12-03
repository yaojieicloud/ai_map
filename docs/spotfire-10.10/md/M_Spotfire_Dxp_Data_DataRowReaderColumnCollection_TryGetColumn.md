# DataRowReaderColumnCollectionTryGetColumn Method (DataColumnSignature, DataRowReaderColumn)

| DataRowReaderColumnCollectionTryGetColumn Method (DataColumnSignature, DataRowReaderColumn) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Try to find a column which matches the column signature.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataRowReaderColumnCollection Class](T_Spotfire_Dxp_Data_DataRowReaderColumnCollection.md)TryGetColumn Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)