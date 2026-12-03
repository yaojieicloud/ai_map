# LibraryBrowserDialogShowDialog Method (IWin32Window)

| LibraryBrowserDialogShowDialog Method (IWin32Window) | Spotfire 15.1 API Reference |
| --- | --- |
Shows the a modal dialog box with the currently active window set as its owner.Namespace:[Spotfire.Dxp.Forms.Dialogs](N_Spotfire_Dxp_Forms_Dialogs.md)Assembly:Spotfire.Dxp.Forms (in Spotfire.Dxp.Forms.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[LibraryBrowserDialog Class](T_Spotfire_Dxp_Forms_Dialogs_LibraryBrowserDialog.md)ShowDialog Overload[Spotfire.Dxp.Forms.Dialogs Namespace](N_Spotfire_Dxp_Forms_Dialogs.md)[Spotfire.Dxp.Framework.LibraryLibraryManager](T_Spotfire_Dxp_Framework_Library_LibraryManager.md)