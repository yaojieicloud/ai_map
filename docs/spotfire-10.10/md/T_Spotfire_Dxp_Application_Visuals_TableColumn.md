# TableColumn Class

| TableColumn Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents a column visible in a table plot.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.VisualsTableColumnNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)