# SourceViewAddRowsAfter Method

| SourceViewAddRowsAfter Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds rows after the specifiedoperation.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14
## See Also

---

##### Reference
[SourceView Class](T_Spotfire_Dxp_Data_SourceView.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)