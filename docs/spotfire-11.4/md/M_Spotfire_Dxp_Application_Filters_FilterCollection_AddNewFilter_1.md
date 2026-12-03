# FilterCollectionAddNewFilter Method (TypeIdentifier, DataColumn)

| FilterCollectionAddNewFilter Method (TypeIdentifier, DataColumn) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a filter and adds it to this FilterCollection. The filter type corresponds to the supplied filter identifier.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[FilterCollection Class](T_Spotfire_Dxp_Application_Filters_FilterCollection.md)AddNewFilter Overload[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)