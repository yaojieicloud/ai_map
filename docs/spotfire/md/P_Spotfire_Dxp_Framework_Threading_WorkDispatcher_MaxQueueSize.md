# WorkDispatcherMaxQueueSize Property

| WorkDispatcherMaxQueueSize Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the maximum allowed number of items waiting to be dispatched.

            Before new items are added, items at the back of the queue will be canceled to make room.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public int MaxQueueSize { get; set; }
```

##### Property Value
Type:Int32The maximum queue size.
## Remarks

---
You must set this to an appropriate positive value for your application.

            If the value is0(the default), all attempts to add items will throw an exception.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[WorkDispatcher Class](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)