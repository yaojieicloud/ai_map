# DataFilteringSelectionCollectionTryGetValue Method

| DataFilteringSelectionCollectionTryGetValue Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Try to get a filtering selection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFilteringSelectionCollection Class](T_Spotfire_Dxp_Data_DataFilteringSelectionCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)