# DocumentViewBeginUse Method

| DocumentViewBeginUse Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Sets the specifed document view as the current view of the document for the current thread.
The current view of the document determines the value of the properties for active page, active visualization, active data table, active marking, and active filtering selection.
This method returns a handle that must be disposed. The current document view will be restored when the handle is disposed.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public static IDisposable BeginUse( DocumentView documentView )
```

##### Parameters
documentViewType:[Spotfire.Dxp.Framework.DocumentModelDocumentView](T_Spotfire_Dxp_Framework_DocumentModel_DocumentView.md)The document view, ornull.
##### Return Value
Type:IDisposableA handle that should be disposed when the specifed view no longer should be the current view.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DocumentView Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentView.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)