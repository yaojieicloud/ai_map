# LibraryBrowserDialogSetItemTypeFilter Method

| LibraryBrowserDialogSetItemTypeFilter Method | Spotfire 15.1 API Reference |
| --- | --- |
Sets the set of library item types that shall be displayed by this dialog.

            By default, only items of type[LibraryItemType](T_Spotfire_Dxp_Framework_Library_LibraryItemType.md).Analysis are displayed.Namespace:[Spotfire.Dxp.Forms.Dialogs](N_Spotfire_Dxp_Forms_Dialogs.md)Assembly:Spotfire.Dxp.Forms (in Spotfire.Dxp.Forms.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[LibraryBrowserDialog Class](T_Spotfire_Dxp_Forms_Dialogs_LibraryBrowserDialog.md)[Spotfire.Dxp.Forms.Dialogs Namespace](N_Spotfire_Dxp_Forms_Dialogs.md)[Spotfire.Dxp.Framework.LibraryLibraryItemType](T_Spotfire_Dxp_Framework_Library_LibraryItemType.md)