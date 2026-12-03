# DocumentViewBeginUse Method

| DocumentViewBeginUse Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sets the specifed document view as the current view of the document for the current thread.
The current view of the document determines the value of the properties for active page, active visualization, active data table, active marking, and active filtering selection.
This method returns a handle that must be disposed. The current document view will be restored when the handle is disposed.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DocumentView Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentView.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)