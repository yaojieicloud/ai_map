# WorkDispatcherAutoDisposeItems Property

| WorkDispatcherAutoDisposeItems Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets a value indicating whether work items should be automatically disposed.

            The default value istrue. Manipulating this flag should be avoided whenever possible.

            Instead use work item handlers to make sure that work items are not disposed too early.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[WorkDispatcher Class](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)[Spotfire.Dxp.Framework.ThreadingWorkItemHandlerTItem](T_Spotfire_Dxp_Framework_Threading_WorkItemHandler_1.md)