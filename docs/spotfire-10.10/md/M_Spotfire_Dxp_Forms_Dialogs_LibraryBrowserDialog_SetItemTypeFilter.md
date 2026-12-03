# LibraryBrowserDialogSetItemTypeFilter Method

| LibraryBrowserDialogSetItemTypeFilter Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Sets the set of library item types that shall be displayed by this dialog.

            By default, only items of type[LibraryItemType](T_Spotfire_Dxp_Framework_Library_LibraryItemType.md).Analysis are displayed.Namespace:[Spotfire.Dxp.Forms.Dialogs](N_Spotfire_Dxp_Forms_Dialogs.md)Assembly:Spotfire.Dxp.Forms (in Spotfire.Dxp.Forms.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void SetItemTypeFilter( params LibraryItemType[] typeOfItemsToShow )
```

##### Parameters
typeOfItemsToShowType:[Spotfire.Dxp.Framework.LibraryLibraryItemType](T_Spotfire_Dxp_Framework_Library_LibraryItemType.md)The type of the items to show in the dialog. Only items of these 

            types can be selected.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | If one or more of the parameters are null. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[LibraryBrowserDialog Class](T_Spotfire_Dxp_Forms_Dialogs_LibraryBrowserDialog.md)[Spotfire.Dxp.Forms.Dialogs Namespace](N_Spotfire_Dxp_Forms_Dialogs.md)[Spotfire.Dxp.Framework.LibraryLibraryItemType](T_Spotfire_Dxp_Framework_Library_LibraryItemType.md)