# SourceViewAddRowsAfter Method

| SourceViewAddRowsAfter Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds rows after the specifiedoperation.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public SourceView AddRowsAfter( DataOperation operation, DataSource dataSource, AddRowsSettings settings )
```

##### Parameters
operationType:[Spotfire.Dxp.Data.DataOperationsDataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)The operation that the added rows should be added after.dataSourceType:[Spotfire.Dxp.DataDataSource](T_Spotfire_Dxp_Data_DataSource.md)The data source to add rows from.settingsType:[Spotfire.Dxp.DataAddRowsSettings](T_Spotfire_Dxp_Data_AddRowsSettings.md)The settings to use when adding the rows.
##### Return Value
Type:[SourceView](T_Spotfire_Dxp_Data_SourceView.md)The resulting source view containing the newly added[AddRowsOperation](T_Spotfire_Dxp_Data_DataOperations_AddRowsOperation.md).
## Remarks

---
Before calling this method, validate that[CanAddRowsAfter(DataOperation)](M_Spotfire_Dxp_Data_SourceView_CanAddRowsAfter.md)returnstrue.
The original source view object is not updated. Instead, a new source view object is returned from this method. Any further operations on the source view should be performed on this new instance.

The affected operations will be refreshed synchronously.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[SourceView Class](T_Spotfire_Dxp_Data_SourceView.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)