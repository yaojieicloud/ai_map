# FilterCollectionAddNewFilter Method (TypeIdentifier, DataColumn)

| FilterCollectionAddNewFilter Method (TypeIdentifier, DataColumn) | Spotfire 15.1 API Reference |
| --- | --- |
Creates a filter and adds it to this FilterCollection. The filter type corresponds to the supplied filter identifier.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public Filter AddNewFilter( TypeIdentifier filterIdentifier, DataColumn dataColumn )
```

##### Parameters
filterIdentifierType:[Spotfire.Dxp.Framework.DocumentModelTypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)The filter identifier.dataColumnType:[Spotfire.Dxp.DataDataColumn](T_Spotfire_Dxp_Data_DataColumn.md)The data column.
##### Return Value
Type:[Filter](T_Spotfire_Dxp_Application_Filters_Filter.md)The Filter that was created and added to this FilterCollection.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[FilterCollection Class](T_Spotfire_Dxp_Application_Filters_FilterCollection.md)AddNewFilter Overload[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)