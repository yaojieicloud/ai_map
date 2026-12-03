# LibraryBrowserDialogShowDialog Method (IWin32Window)

| LibraryBrowserDialogShowDialog Method (IWin32Window) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Shows the a modal dialog box with the currently active window set as its owner.Namespace:[Spotfire.Dxp.Forms.Dialogs](N_Spotfire_Dxp_Forms_Dialogs.md)Assembly:Spotfire.Dxp.Forms (in Spotfire.Dxp.Forms.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public DialogResult ShowDialog( IWin32Window owner )
```

##### Parameters
ownerType:System.Windows.FormsIWin32WindowThe control that owns this dialog.
##### Return Value
Type:DialogResultOne of the System.Windows.Forms.DialogResult values.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| [LibraryException](T_Spotfire_Dxp_Framework_Library_LibraryException.md) | If the library cannot be accessed, for instance when working offline. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[LibraryBrowserDialog Class](T_Spotfire_Dxp_Forms_Dialogs_LibraryBrowserDialog.md)ShowDialog Overload[Spotfire.Dxp.Forms.Dialogs Namespace](N_Spotfire_Dxp_Forms_Dialogs.md)[Spotfire.Dxp.Framework.LibraryLibraryManager](T_Spotfire_Dxp_Framework_Library_LibraryManager.md)