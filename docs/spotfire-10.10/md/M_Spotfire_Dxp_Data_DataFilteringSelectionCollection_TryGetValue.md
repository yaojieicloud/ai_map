# DataFilteringSelectionCollectionTryGetValue Method

| DataFilteringSelectionCollectionTryGetValue Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Try to get a filtering selection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public bool TryGetValue( string name, out DataFilteringSelection dataSelection )
```

##### Parameters
nameType:SystemStringThe name of the filtering selection.dataSelectionType:[Spotfire.Dxp.DataDataFilteringSelection](T_Spotfire_Dxp_Data_DataFilteringSelection.md)The filtering selection will be assigned

            to this parameter if it exists, null will be assigned otherwise.
##### Return Value
Type:BooleanTrue if the filtering selection was retrieved, false 

            otherwise.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataFilteringSelectionCollection Class](T_Spotfire_Dxp_Data_DataFilteringSelectionCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)