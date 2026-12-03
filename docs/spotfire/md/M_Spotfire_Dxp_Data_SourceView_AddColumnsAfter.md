# SourceViewAddColumnsAfter Method

| SourceViewAddColumnsAfter Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds columns after the specifiedoperation.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public SourceView AddColumnsAfter( DataOperation operation, DataSource dataSource, AddColumnsSettings settings )
```

##### Parameters
operationType:[Spotfire.Dxp.Data.DataOperationsDataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)The operation that the added columns should be added after.dataSourceType:[Spotfire.Dxp.DataDataSource](T_Spotfire_Dxp_Data_DataSource.md)The data source to add columns from.settingsType:[Spotfire.Dxp.DataAddColumnsSettings](T_Spotfire_Dxp_Data_AddColumnsSettings.md)The settings to use when adding the columns.
##### Return Value
Type:[SourceView](T_Spotfire_Dxp_Data_SourceView.md)The resulting source view containing the newly added[AddColumnsOperation](T_Spotfire_Dxp_Data_DataOperations_AddColumnsOperation.md).
## Remarks

---
Before calling this method, validate that[CanAddColumnsAfter(DataOperation)](M_Spotfire_Dxp_Data_SourceView_CanAddColumnsAfter.md)returnstrue.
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