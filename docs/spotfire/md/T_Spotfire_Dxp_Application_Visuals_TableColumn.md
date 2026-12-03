# TableColumn Class

| TableColumn Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a column visible in a table plot.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.VisualsTableColumnNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[NotPersistedAttribute] public sealed class TableColumn
```

The TableColumn type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataColumn](P_Spotfire_Dxp_Application_Visuals_TableColumn_DataColumn.md) | Gets the DataColumn associated with this object. This property is null for virtual columns. |
|   | [Name](P_Spotfire_Dxp_Application_Visuals_TableColumn_Name.md) | The name of the column. |
|   | [ValueRendererSettings](P_Spotfire_Dxp_Application_Visuals_TableColumn_ValueRendererSettings.md) | Gets the column's value renderer model/settings. |
|   | [Width](P_Spotfire_Dxp_Application_Visuals_TableColumn_Width.md) | Gets or sets the width. |
|   | [VirtualColumn](P_Spotfire_Dxp_Application_Visuals_TableColumn_VirtualColumn.md) | Gets the VirtualColumn associated with this object. This property is null if this table column is based on a DataColumn. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)