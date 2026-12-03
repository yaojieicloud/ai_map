# LibraryBrowserDialogShowDialog Method (IWin32Window)

| LibraryBrowserDialogShowDialog Method (IWin32Window) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Shows the a modal dialog box with the currently active window set as its owner.Namespace:[Spotfire.Dxp.Forms.Dialogs](N_Spotfire_Dxp_Forms_Dialogs.md)Assembly:Spotfire.Dxp.Forms (in Spotfire.Dxp.Forms.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[LibraryBrowserDialog Class](T_Spotfire_Dxp_Forms_Dialogs_LibraryBrowserDialog.md)ShowDialog Overload[Spotfire.Dxp.Forms.Dialogs Namespace](N_Spotfire_Dxp_Forms_Dialogs.md)[Spotfire.Dxp.Framework.LibraryLibraryManager](T_Spotfire_Dxp_Framework_Library_LibraryManager.md)