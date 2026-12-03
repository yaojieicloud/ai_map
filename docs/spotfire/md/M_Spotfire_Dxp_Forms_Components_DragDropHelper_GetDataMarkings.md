# DragDropHelperGetDataMarkings Method

| DragDropHelperGetDataMarkings Method | Spotfire 15.1 API Reference |
| --- | --- |
Retrieves a list of[DataMarkingSelection](T_Spotfire_Dxp_Data_DataMarkingSelection.md)objects from the data object.Namespace:[Spotfire.Dxp.Forms.Components](N_Spotfire_Dxp_Forms_Components.md)Assembly:Spotfire.Dxp.Forms (in Spotfire.Dxp.Forms.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static IList<DataMarkingSelection> GetDataMarkings( IDataObject dataObject )
```

##### Parameters
dataObjectType:System.Windows.FormsIDataObjectThe data object to retrieve data from.
##### Return Value
Type:IList[DataMarkingSelection](T_Spotfire_Dxp_Data_DataMarkingSelection.md)A list of[DataMarkingSelection](T_Spotfire_Dxp_Data_DataMarkingSelection.md)objects, or null if none where found.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DragDropHelper Class](T_Spotfire_Dxp_Forms_Components_DragDropHelper.md)[Spotfire.Dxp.Forms.Components Namespace](N_Spotfire_Dxp_Forms_Components.md)