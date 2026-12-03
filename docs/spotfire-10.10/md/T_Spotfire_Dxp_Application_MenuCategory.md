# MenuCategory Class

| MenuCategory Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Describes what menu category a[Tool](T_Spotfire_Dxp_Application_Tool.md)belongs to.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.ApplicationMenuCategoryNamespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class MenuCategory
```

The MenuCategory type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateCustom](M_Spotfire_Dxp_Application_MenuCategory_CreateCustom.md) | Creates a custom menu category that is added as a new menu item in the toolbar. The path parameter specifies a menu path, where the first element is added as a top level menu item to the toolbar. The tool is added as a child to the last part of the path. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Fields

---

|   | Name | Description |
| --- | --- | --- |
|   | [Default](F_Spotfire_Dxp_Application_MenuCategory_Default.md) | Gets the general menu category. The tool is displayed in the default location in the user interface. The location is determined by the tool context. |
|   | [Export](F_Spotfire_Dxp_Application_MenuCategory_Export.md) | Gets the export menu category. The tool is displayed on the export menu in the user interface. |
|   | [FileOpen](F_Spotfire_Dxp_Application_MenuCategory_FileOpen.md) | Gets the file open menu category. The tool is available in the user interface on the Other tab of the Files and data flyout. |
|   | [FileSave](F_Spotfire_Dxp_Application_MenuCategory_FileSave.md) | Gets the file save menu category. The tool is displayed on the save as menu in the user interface. |
Top
## Remarks

---
This will control where in the user interface the tool is displayed.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)