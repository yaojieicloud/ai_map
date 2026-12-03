# DataRowReaderColumnCollectionTryGetColumn Method (DataColumnSignature, DataRowReaderColumn)

| DataRowReaderColumnCollectionTryGetColumn Method (DataColumnSignature, DataRowReaderColumn) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Try to find a column which matches the column signature.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataRowReaderColumnCollection Class](T_Spotfire_Dxp_Data_DataRowReaderColumnCollection.md)TryGetColumn Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)