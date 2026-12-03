# WorkDispatcherAutoDisposeItems Property

| WorkDispatcherAutoDisposeItems Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets a value indicating whether work items should be automatically disposed.

            The default value istrue. Manipulating this flag should be avoided whenever possible.

            Instead use work item handlers to make sure that work items are not disposed too early.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public bool AutoDisposeItems { get; set; }
```

##### Property Value
Type:Booleantrueif work items should be automatically disposed; otherwise,false.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[WorkDispatcher Class](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)[Spotfire.Dxp.Framework.ThreadingWorkItemHandlerTItem](T_Spotfire_Dxp_Framework_Threading_WorkItemHandler_1.md)